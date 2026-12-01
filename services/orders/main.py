"""Orders service: lists products, takes orders, and asks payments to charge for them.

Since week 4, customers must sign in: every order request carries a token from
Keycloak, and orders checks it before doing anything.

Settings come from environment variables (see .env.example):
  PRODUCTS_FILE     where the product list is (a CSV file)
  PAYMENTS_URL      where the payments service is
  PAYMENTS_API_KEY  the shared secret payments expects
  DATABASE_URL      where orders are saved
  AUTH_ISSUER       who issues the tokens we trust (Keycloak's "shop" realm)
  AUTH_JWKS_URL     where to fetch Keycloak's public keys, to check tokens
"""
import csv
import os

import httpx
import jwt
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

PRODUCTS_FILE = os.environ.get("PRODUCTS_FILE", "../../data/products.csv")
PAYMENTS_URL = os.environ.get("PAYMENTS_URL", "http://localhost:8001")
PAYMENTS_API_KEY = os.environ.get("PAYMENTS_API_KEY", "")
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///orders.db")
AUTH_ISSUER = os.environ.get("AUTH_ISSUER", "http://localhost:8080/realms/shop")
AUTH_JWKS_URL = os.environ.get("AUTH_JWKS_URL", AUTH_ISSUER + "/protocol/openid-connect/certs")
WEB_ORIGIN = os.environ.get("WEB_ORIGIN", "http://localhost:3000")

app = FastAPI(title="Orders service")

# Let the shop's web page (a different address: port 3000) call this API from the browser.
app.add_middleware(CORSMiddleware, allow_origins=[WEB_ORIGIN], allow_methods=["*"], allow_headers=["*"])


# ---- The database: one table, "orders" ----

class Base(DeclarativeBase):
    pass


class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    customer: Mapped[str]
    product_id: Mapped[int]
    quantity: Mapped[int]
    total: Mapped[int]
    status: Mapped[str]


engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)


# ---- The products, read from the CSV file ----

def load_products():
    with open(PRODUCTS_FILE, newline="", encoding="utf-8") as f:
        return {int(row["id"]): {"id": int(row["id"]), "name": row["name"], "price": int(row["price"])}
                for row in csv.DictReader(f)}


PRODUCTS = load_products()


# ---- Who's asking? Check the token on every request that needs it ----

class User(BaseModel):
    username: str


keycloak_keys = jwt.PyJWKClient(AUTH_JWKS_URL)


def current_user(authorization: str = Header(default="")):
    """Read the token from the "Authorization: Bearer ..." header, and check it."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="sign in first: no token")
    token = authorization.removeprefix("Bearer ")
    try:
        key = keycloak_keys.get_signing_key_from_jwt(token)  # Keycloak's public key
        claims = jwt.decode(token, key.key, algorithms=["RS256"], issuer=AUTH_ISSUER,
                            options={"verify_aud": False})
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="token expired: sign in again")
    except jwt.PyJWTError as e:
        raise HTTPException(status_code=401, detail=f"invalid token: {e}")
    return User(username=claims["preferred_username"])


# ---- The API ----

class OrderRequest(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)
    card_number: str


def as_dict(order):
    return {"id": order.id, "customer": order.customer, "product_id": order.product_id,
            "quantity": order.quantity, "total": order.total, "status": order.status}


@app.get("/health")
def health():
    return {"status": "ok", "service": "orders"}


@app.get("/products")
def list_products():
    return list(PRODUCTS.values())


@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = PRODUCTS.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"no product with id {product_id}")
    return product


@app.post("/orders", status_code=201)
def place_order(request: OrderRequest, user: User = Depends(current_user)):
    product = PRODUCTS.get(request.product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"no product with id {request.product_id}")
    total = product["price"] * request.quantity

    with Session(engine) as db:
        order = Order(customer=user.username, product_id=request.product_id,
                      quantity=request.quantity, total=total, status="new")
        db.add(order)
        db.commit()

        payment = charge(order.id, total, request.card_number)
        order.status = "paid" if payment["status"] == "approved" else "payment declined"
        db.commit()
        print(f"orders: order {order.id} by {user.username}, {request.quantity} x {product['name']}, "
              f"{total} rupees, {order.status}")
        return as_dict(order)


@app.get("/orders")
def list_orders(user: User = Depends(current_user)):
    """The signed-in customer's own orders."""
    with Session(engine) as db:
        query = select(Order).where(Order.customer == user.username).order_by(Order.id)
        return [as_dict(order) for order in db.scalars(query)]


@app.get("/orders/{order_id}")
def get_order(order_id: int, user: User = Depends(current_user)):
    with Session(engine) as db:
        order = db.get(Order, order_id)
        if order is None or order.customer != user.username:
            raise HTTPException(status_code=404, detail=f"no order with id {order_id}")
        return as_dict(order)

def charge(order_id, amount, card_number):
    """Ask the payments service to charge the customer."""
    try:
        r = httpx.post(f"{PAYMENTS_URL}/payments", timeout=5,
                       headers={"X-API-Key": PAYMENTS_API_KEY},
                       json={"order_id": order_id, "amount": amount, "card_number": card_number})
    except httpx.HTTPError as e:
        print(f"orders: couldn't reach payments at {PAYMENTS_URL}: {e}")
        raise HTTPException(status_code=502, detail="payments service unreachable")
    if r.status_code != 200:
        print(f"orders: payments said {r.status_code}: {r.text}")
        raise HTTPException(status_code=502, detail=f"payments service said {r.status_code}")
    return r.json()
