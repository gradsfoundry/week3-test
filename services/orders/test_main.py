import os
import tempfile

# A fresh database file, just for the tests
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")

import main  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

client = TestClient(main.app)


def fake_charge(order_id, amount, card_number):
    """Stands in for the payments service, so these tests only test orders."""
    return {"status": "declined" if card_number == "4000000000000002" else "approved"}


main.charge = fake_charge

# Stand-ins for signed-in people, so the tests don't need Keycloak running.
ASHA = main.User(username="asha")
RAVI = main.User(username="ravi")


def signed_in_as(user):
    """Make every request in this test come from `user`."""
    main.app.dependency_overrides[main.current_user] = lambda: user


def place(product_id=1, quantity=2, card="4111111111111111"):
    return client.post("/orders", json={"product_id": product_id, "quantity": quantity, "card_number": card})


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_lists_products():
    products = client.get("/products").json()
    assert len(products) > 0
    assert {"id", "name", "price"} <= products[0].keys()


def test_gets_one_product():
    assert client.get("/products/2").json()["id"] == 2
    assert client.get("/products/999").status_code == 404


def test_places_and_finds_an_order():
    signed_in_as(ASHA)
    r = place()
    assert r.status_code == 201
    order = r.json()
    assert order["status"] == "paid"
    assert order["customer"] == "asha"
    assert order["total"] == 2 * main.PRODUCTS[1]["price"]
    assert client.get(f"/orders/{order['id']}").json() == order


def test_declined_card():
    signed_in_as(ASHA)
    assert place(card="4000000000000002").json()["status"] == "payment declined"


def test_unknown_product():
    signed_in_as(ASHA)
    assert place(product_id=999).status_code == 404


def test_quantity_must_be_positive():
    signed_in_as(ASHA)
    assert place(quantity=-3).status_code == 422


def test_customers_list_only_their_own_orders():
    signed_in_as(RAVI)
    place()
    signed_in_as(ASHA)
    orders = client.get("/orders").json()
    assert orders and all(o["customer"] == "asha" for o in orders)


def test_no_token_is_refused():
    main.app.dependency_overrides.clear()
    assert client.get("/orders").status_code == 401


def test_customers_cant_see_each_others_orders():
    signed_in_as(RAVI)
    ravis = place().json()
    signed_in_as(ASHA)
    assert client.get(f"/orders/{ravis['id']}").status_code == 404
