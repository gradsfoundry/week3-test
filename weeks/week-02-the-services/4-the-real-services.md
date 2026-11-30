# Part 4: The real services

[Week 2](README.md) › Part 4 of 6

**In this part:** Bring in the team's orders and payments services, run them, and test every API, one by one.

---

## 10. Bring in the code

The orders and payments services are built the same way as your skeleton: FastAPI, uv, a health check, tests. They just do more.

Start a branch:
```
git checkout -b add-orders-and-payments
```

In VS Code's file panel, open `weeks/week-02-the-services/code`. Right-click the `orders` folder → **Copy**, then right-click your `services` folder → **Paste**. Do the same for `payments`. You now have:
```text
services/
  skeleton/    yours, from Parts 1–3
  orders/      takes customers' orders
  payments/    charges customers
```

Each one has a `main.py` (the service), a `test_main.py` (its tests), a `pyproject.toml` and `uv.lock` (its packages), a `requests/` folder (example requests to send it), and a `.env.example`.

---

## 11. Payments

### Read it first

Open `services/payments/main.py`. It's short. Three things to notice:
- **`PaymentRequest`** describes what a payment request must contain: an order ID, an amount above 0, and a card number. FastAPI uses **Pydantic** to check every request against it, and rejects anything that doesn't match.
- **The API key.** Payments only accepts callers that send the right key, in a header called `X-API-Key`. This **shared secret** is how payments knows the request really came from orders.
- **No real bank.** Every card is approved, except the test card `4000000000000002`, which is always declined. That's how payment providers let you test a "declined" without real money.

**Pydantic:** *"Pydantic is the most widely used data validation library for Python."* ([Pydantic](https://docs.pydantic.dev/latest/))

### Settings: environment variables and `.env`

The service reads its key from an **environment variable**, `PAYMENTS_API_KEY`: a setting given to a program from outside its code. The same code then runs anywhere, on your laptop, in a container or in the cloud, each with its own settings. And secrets never have to be written into the code, or into Git.

For your laptop, the settings go in a file called `.env`. Make one from the example:
```
cd services/payments
cp .env.example .env
```
Open `services/payments/.env` in VS Code, replace `change-me-to-a-long-random-string` with a long, made-up string of your own, and save.

`.env` is listed in your repo's `.gitignore`, so it's never committed. `.env.example` is committed: it shows the team which settings exist, without the real values.

### Run it

```
uv run --env-file .env uvicorn main:app --port 8001 --reload
```
`--env-file .env` gives the service the settings from `.env`. Payments runs on port **8001**, so it doesn't clash with orders on 8000.

### Test every API

Open a **second terminal**. Stay at the top of your repo. The health check first:
```
curl http://localhost:8001/health
```

**You'll see:**
```text
{"status":"ok","service":"payments"}
```

Now ask for a payment, **without** the key:
```
curl -i -X POST -H "Content-Type: application/json" -d @services/payments/requests/payment.json http://localhost:8001/payments
```
- `-X POST`: a **POST** request sends data to the service (GET only asks for it).
- `-H "Content-Type: application/json"`: a **header** saying "the data I'm sending is JSON".
- `-d @services/payments/requests/payment.json`: the data, read from that file. Open it to see what's sent.

**You'll see something like:**
```text
HTTP/1.1 401 Unauthorized
...
{"detail":"wrong or missing API key"}
```
**401** means "you're not allowed in". Now send the key: add `-H "X-API-Key: YOUR-KEY"`, with the key from your `.env`:
```
curl -X POST -H "Content-Type: application/json" -H "X-API-Key: YOUR-KEY" -d @services/payments/requests/payment.json http://localhost:8001/payments
```

**You'll see something like:**
```text
{"payment_id":"d9617d36-ec21-4b0e-beb9-402c22138a4c","order_id":1,"status":"approved"}
```
Look at the first terminal: payments logged both requests, the 401 and the approved payment.

### Run its tests

```
cd services/payments
uv run pytest
cd ../..
```

**You'll see something like:**
```text
test_main.py ....                                                        [100%]
============================== 4 passed in 0.15s ===============================
```
Open `test_main.py`: one test for each thing payments must do. Approve a normal card, decline the test card, turn away a wrong key.

---

## 12. Orders

### Read it first

Open `services/orders/main.py`. Follow what happens when an order comes in, in `place_order`:
1. Find the product in the product list, which is read from `data/products.csv`. No such product? **404**.
2. Work out the total: price × quantity.
3. **Save the order** in the database, with status `new`.
4. **Call payments** (in `charge`), sending the shared secret.
5. Update the order to `paid` or `payment declined`, and send it back.

Orders keeps its orders in a database. Which one is another setting, `DATABASE_URL`. When it isn't set, orders uses **SQLite**, a database in a single file, so there's nothing to install. In Part 5 it switches to a real database server.

| | What it is | Simply |
|---|---|---|
| **SQLite** | *"SQLite is an embedded SQL database engine."* ([sqlite.org](https://www.sqlite.org/about.html)) | a whole database in one file. Great for laptops and tests |
| **SQLAlchemy** | *"SQLAlchemy is the Python SQL toolkit and Object Relational Mapper that gives application developers the full power and flexibility of SQL."* ([sqlalchemy.org](https://www.sqlalchemy.org/)) | lets the code save and load orders as Python objects, and works the same with SQLite or Postgres |

### Run it

Keep payments running. Open a **third terminal**:
```
cd services/orders
cp .env.example .env
```
Open `services/orders/.env`, and set `PAYMENTS_API_KEY` to **exactly** the same key as in payments' `.env`. Save. Then:
```
uv run --env-file .env uvicorn main:app --port 8000 --reload
```

### Test every API

Back in your second terminal, at the top of your repo:

| Try | Command | You'll see |
|---|---|---|
| health | `curl http://localhost:8000/health` | `{"status":"ok","service":"orders"}` |
| the products | `curl http://localhost:8000/products` | the list from `data/products.csv`, as JSON |
| place an order | `curl -X POST -H "Content-Type: application/json" -d @services/orders/requests/order.json http://localhost:8000/orders` | `{"id":1,"product_id":1,"quantity":2,"total":500,"status":"paid"}` |
| look it up | `curl http://localhost:8000/orders/1` | the same order |
| a declined card | `curl -X POST -H "Content-Type: application/json" -d @services/orders/requests/order-declined.json http://localhost:8000/orders` | `"status":"payment declined"` |
| a bad quantity | `curl -i -X POST -H "Content-Type: application/json" -d @services/orders/requests/order-bad.json http://localhost:8000/orders` | `422 Unprocessable Entity`: quantity must be greater than 0 |
| no such order | `curl -i http://localhost:8000/orders/99` | `404 Not Found` |

**Now look at both service terminals** after placing an order. Orders logged it:
```text
orders: order 1, 2 x Filter coffee powder 500 g, 500 rupees, paid
```
And payments logged the charge:
```text
payments: order 1, 500 rupees, approved
```
**One request from you, two services working together.** That's the system.

The status codes you've now seen:

| Code | Means |
|---|---|
| **200** OK | it worked |
| **201** Created | it worked, and something new was made (your order) |
| **401** Unauthorized | wrong or missing key |
| **404** Not Found | no such thing |
| **422** Unprocessable Entity | the data you sent isn't valid |
| **500** Internal Server Error | the service itself went wrong |

([HTTP status codes, on MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status))

### Run its tests

```
cd services/orders
uv run pytest
cd ../..
```

**You'll see something like:**
```text
test_main.py ......                                                      [100%]
============================== 6 passed in 0.27s ===============================
```
Open `test_main.py`, and look at `fake_charge`. The tests swap the real payments call for a fake one, so they test **only** orders, and don't need payments running. That's a common trick: test one piece at a time.

### Keep the database file out of Git

Running orders made a file: `services/orders/orders.db`, the SQLite database. Data doesn't belong in Git. Open `.gitignore` at the top of your repo, add this line at the end, and save:
```text
*.db
```

### Save your work

```
git status
```
Check that `.env` and `orders.db` are **not** in the list. Then:
```
git add services .gitignore
git commit -m "Add the orders and payments services"
```
Keep this branch: Part 5 carries on with it.

Stop both services: **Ctrl+C** in each of their terminals.

---

✅ **Part 4 done.** Next: **[Part 5: Wire it together](5-wire-it-together.md)** →
