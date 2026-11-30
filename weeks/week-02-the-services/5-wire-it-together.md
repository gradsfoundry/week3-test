# Part 5: Wire it together

[Week 2](README.md) › Part 5 of 6

**In this part:** Run orders, payments and a real database together with one command, follow one order through all of them, and fix the week's incident.

---

## 13. A Dockerfile for each service

You wrote one for the skeleton in Part 3. The real services need the same thing. Create `services/payments/Dockerfile`:
```dockerfile
FROM python:3.13-slim
WORKDIR /app
RUN pip install uv
COPY pyproject.toml uv.lock ./
RUN uv sync --no-dev
COPY main.py ./
ENV PYTHONUNBUFFERED=1
CMD ["uv", "run", "--no-dev", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```
And `services/orders/Dockerfile`: the same, but with `"8000"` as the port on the last line.

Two differences from the skeleton's:
- the **port**: payments listens on 8001, orders on 8000;
- `ENV PYTHONUNBUFFERED=1`: Python normally holds back what the code prints, and sends it out in batches. This makes it send each line straight away, so the services' log lines show up as they happen.

---

## 14. Docker Compose

📖 **Official docs:** [Docker Compose](https://docs.docker.com/compose/), and [the official Postgres image](https://hub.docker.com/_/postgres).

**What it is:** *"Docker Compose is a tool for defining and running multi-container applications."* ([Docker Docs](https://docs.docker.com/compose/))

**Simply:** instead of typing a long `docker run` for each container, you describe them all in one file, and start them together with one command. Compose also puts them on one network, so they find each other by name, just like in Part 3.

The database is **PostgreSQL** (Postgres, for short): *"a powerful, open source object-relational database system"* ([postgresql.org](https://www.postgresql.org/about/)). Unlike SQLite's single file, it's a database **server**: the kind real services use, shared by many connections at once. It runs in its own container, from the official image.

### The settings

Compose reads its secrets from a `.env` file at the **top of your repo**. Create `.env` there, with two lines (use your own made-up values):
```text
PAYMENTS_API_KEY=a-long-made-up-key-for-payments
POSTGRES_PASSWORD=a-made-up-database-password
```
Like the others, this `.env` is never committed.

### The compose file

Create `compose.yaml` at the top of your repo:
```yaml
services:
  orders:
    build: services/orders
    ports:
      - "8000:8000"
    environment:
      PRODUCTS_FILE: /data/products.csv
      PAYMENTS_URL: http://payments:8001
      PAYMENTS_API_KEY: ${PAYMENTS_API_KEY}
      DATABASE_URL: postgresql+psycopg://shop:${POSTGRES_PASSWORD}@db:5432/shop
    volumes:
      - ./data:/data
    depends_on:
      db:
        condition: service_healthy

  payments:
    build: services/payments
    environment:
      PAYMENTS_API_KEY: ${PAYMENTS_API_KEY}

  db:
    image: postgres:17
    environment:
      POSTGRES_USER: shop
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: shop
    volumes:
      - db-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "shop"]
      interval: 2s
      retries: 15

volumes:
  db-data:
```

Three containers, called `orders`, `payments` and `db`. What's worth noticing:
- **`build`**: build the image from that folder's Dockerfile. **`image`**: use a ready-made one (Postgres).
- **`ports`**: only orders is published to your laptop. Payments and the database are only reachable **inside** the network, by orders. That's on purpose: customers never talk to payments directly.
- **`environment`**: the same settings your `.env` files gave each service in Part 4. Each `${...}` is filled in from the `.env` at the top of your repo.
- **Names as addresses**: orders finds payments at `http://payments:8001`, and the database at `db:5432`. Never `localhost` (Part 3!).
- **`volumes`**: `./data:/data` shares your `data` folder with orders, for the product list. `db-data` is where Postgres keeps its data, so it survives when containers are removed.
- **`depends_on` and `healthcheck`**: start orders only once the database says it's ready. Health checks again.

### Start everything

```
docker compose up --build
```
The first time, it builds both images and downloads Postgres, so give it a minute or two. Then the logs of all three containers scroll in this one terminal, each line starting with its container's name.

In your second terminal, place an order:
```
curl -X POST -H "Content-Type: application/json" -d @services/orders/requests/order.json http://localhost:8000/orders
```

**You'll see something like:**
```text
{"id":1,"product_id":1,"quantity":2,"total":500,"status":"paid"}
```
And in the compose terminal, both services log it:
```text
payments-1  | payments: order 1, 500 rupees, approved
orders-1    | orders: order 1, 2 x Filter coffee powder 500 g, 500 rupees, paid
```

Look at Docker Desktop → **Containers**: one group, with three containers in it.

### Look inside the database

```
docker compose exec db psql -U shop -d shop -c "select * from orders;"
```
`docker compose exec db` runs a command inside the `db` container. `psql` is Postgres's own terminal tool.

**You'll see:**
```text
 id | product_id | quantity | total | status
----+------------+----------+-------+--------
  1 |          1 |        2 |   500 | paid
(1 row)
```
Your order, in a real database.

### Does it survive a restart?

Press **Ctrl+C** in the compose terminal, then remove the containers and start fresh ones:
```
docker compose down
docker compose up
```
Then:
```
curl http://localhost:8000/orders/1
```
Your order is still there: the containers are new, but Postgres's data was kept in the `db-data` volume.

---

## 15. Follow one order, end to end

Here's everything that happened when you placed that order:

```mermaid
flowchart LR
  YOU["You (curl)"] -->|"POST /orders, port 8000"| ORD["orders container"]
  ORD -->|"POST /payments, with the API key"| PAY["payments container"]
  PAY -->|"approved"| ORD
  ORD -->|"save the order"| DB[("db container: Postgres")]
  ORD -->|"201: the order, as JSON"| YOU
```

1. curl sends a **POST** to port 8000 on your laptop; Docker passes it to the orders container.
2. Orders finds the product, and works out the total.
3. Orders saves the order in Postgres (`db:5432`), as `new`.
4. Orders calls payments (`http://payments:8001`), with the shared secret in the `X-API-Key` header.
5. Payments checks the key, approves the card, and answers.
6. Orders marks the order `paid`, and sends it back to you, with **201 Created**.

If you can explain these six steps, you understand the system.

---

## 16. The week's incident

> **From:** Arun
>
> Hey Demo, nobody can place an order any more! Every order fails. I only changed a setting in payments… 😬

To see what happened, open `compose.yaml`, and change the payments service's key:
```yaml
  payments:
    build: services/payments
    environment:
      PAYMENTS_API_KEY: a-new-key
```
Save, and apply the change (`-d` keeps it in the background):
```
docker compose up -d
```
Place an order:
```
curl -X POST -H "Content-Type: application/json" -d @services/orders/requests/order.json http://localhost:8000/orders
```

**You'll see:**
```text
{"detail":"payments service said 401"}
```

**Investigate**, the way engineers do: read the logs.
```
docker compose logs orders
```
Near the end:
```text
orders-1  | orders: payments said 401: {"detail":"wrong or missing API key"}
```
Orders is still sending the **old** key; payments now expects the **new** one. The same secret lives in two places, and they no longer match.

**Fix it:** put `${PAYMENTS_API_KEY}` back in `compose.yaml`, save, and run `docker compose up -d`. Place an order: `paid` again.

**One more:** what if payments is down altogether?
```
docker compose stop payments
```
Place an order: `{"detail":"payments service unreachable"}`. The logs say why: orders couldn't reach payments. Start it again with `docker compose start payments`.

Remember this shared secret. It's simple, but it has to be copied everywhere it's used, and it never changes on its own. We'll come back to it.

Stop everything:
```
docker compose down
```

### Save your work

```
git status
```
Make sure `.env` isn't listed. Then:
```
git add services compose.yaml
git commit -m "Run orders, payments and Postgres with docker compose"
git push -u origin add-orders-and-payments
```
On GitHub: **Compare & pull request**, describe what you added, then **Create pull request → Merge pull request → Delete branch**. Then `git checkout main` and `git pull`.

---

✅ **Part 5 done.** Next: **[Part 6: Your change](6-your-change.md)** →
