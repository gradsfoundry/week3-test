# Part 3: Orders checks who's asking

[Week 4](README.md) › Part 3 of 5

**In this part:** Bring in the new version of orders, read what changed, and check that each kind of user sees exactly what they should.

---

## 6. The new orders service

Arun has already changed orders to check tokens, the same way your skeleton does. Bring in his version: from `weeks/week-04-sign-in/code/orders`, copy these files into `services/orders`, replacing the old ones (VS Code asks before replacing: say yes):
- `main.py`, `test_main.py`, `pyproject.toml`, `uv.lock`, `.env.example`

### Review the change

Before running someone else's code, read what they changed. That's what a **code review** is. Git shows you exactly what's different from your last commit:
```
git diff services/orders/main.py
```
(Press **q** to close it.) Lines starting with `+` are new; `-` were removed. Look for:
- **`current_user`**: almost the same as your skeleton's `/me`. It reads the token, checks it, and returns the user's name. Any endpoint that says `user: User = Depends(current_user)` only runs for a signed-in user.
- **`Order` has a new column, `customer`**: who placed it.
- **`place_order`**: the order is saved with the customer's name.
- **`list_orders`**, new: `GET /orders`, the signed-in customer's own orders.
- **CORS**, near the top: lets the web shop (Part 4) call orders from the browser.

No token, or a bad one, gets **401 Unauthorized**: "I don't know who you are".

Keep `get_order` in mind (`GET /orders/{order_id}`). You'll come back to it in Part 5.

### Tell orders where Keycloak is

Orders needs two settings. In `compose.yaml`, add these two lines to the `orders` service's `environment:`, under `DATABASE_URL`:
```yaml
      AUTH_ISSUER: http://localhost:8080/realms/shop
      AUTH_JWKS_URL: http://keycloak:8080/realms/shop/protocol/openid-connect/certs
```
Why two different addresses for the same Keycloak?
- **`AUTH_ISSUER`** must match the `iss` in the token **exactly**. Tokens are handed out to your **laptop** and **browser**, which reach Keycloak at `localhost:8080`. So every token says `iss: http://localhost:8080/realms/shop` (that's what `KC_HOSTNAME` in Part 1 makes sure of).
- **`AUTH_JWKS_URL`** is where orders **fetches** Keycloak's public keys from. Orders runs in a container, where `localhost` means orders itself (week 2, Part 3!). It reaches Keycloak by its container name: `keycloak:8080`.

Getting this wrong is a classic: the keys can't be fetched, or every token is "from the wrong issuer". Now you know why.

### Start fresh

The `orders` table has a new column, `customer`. The database you created in week 2 has the old table, without it. On a laptop, the simplest fix is to throw the old database away and start again:
```
docker compose down -v
```
`-v` also deletes the **volumes**, so the old orders go too. (Real teams never do this with real data: they use **migrations**, small scripts that change a table without losing what's in it. For now, starting fresh is fine.)

Start everything, rebuilding orders:
```
docker compose up -d --build
```
Wait for Keycloak to be ready (`docker compose logs keycloak`, as in Part 1).

---

## 7. Test it, as each kind of user

Get a token for each user (they last five minutes: if one expires, run its line again):
```
python tools/sign-in.py asha
python tools/sign-in.py ravi
```
Then, from the top of your repo:

| Who | Try | Command | You'll see |
|---|---|---|---|
| nobody | place an order | `curl -X POST -H "Content-Type: application/json" -d @services/orders/requests/order.json http://localhost:8000/orders` | `{"detail":"sign in first: no token"}` |
| Asha | place an order | `curl -X POST -H "Content-Type: application/json" -H @token-asha.txt -d @services/orders/requests/order.json http://localhost:8000/orders` | `{"id":1,"customer":"asha",...,"status":"paid"}` |
| Ravi | place an order | `curl -X POST -H "Content-Type: application/json" -H @token-ravi.txt -d @services/orders/requests/order-declined.json http://localhost:8000/orders` | `{"id":2,"customer":"ravi",...,"status":"payment declined"}` |
| Asha | list her orders | `curl -H @token-asha.txt http://localhost:8000/orders` | **only** order 1 |

The log now says **who** ordered:
```
docker compose logs orders
```
```text
orders-1  | orders: order 1 by asha, 2 x Filter coffee powder 500 g, 500 rupees, paid
orders-1  | orders: order 2 by ravi, 1 x Groundnut oil 1 L, 180 rupees, payment declined
```

### Run the tests

```
cd services/orders
uv run pytest
cd ../..
```

**You'll see something like:**
```text
test_main.py .........                                                   [100%]
============================== 9 passed in 0.42s ===============================
```
Open `test_main.py`, and look at `signed_in_as`. The tests don't need Keycloak running: they tell FastAPI to skip the token check, and pretend a request comes from Asha or Ravi. Like `fake_charge` for payments in week 2, it tests **one piece at a time**.

Commit:
```
git add services/orders compose.yaml
git commit -m "Orders checks who's asking"
```

---

✅ **Part 3 done.** Next: **[Part 4: The web shop](4-the-web-shop.md)** →
