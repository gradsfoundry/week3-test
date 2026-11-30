# Part 6: Your change

[Week 2](README.md) › Part 6 of 6

**In this part:** Make your first change to the orders service, with a test, through a pull request. Then write down how the system works, in your own words.

---

## 17. Your first task

> **From:** Kavya
>
> The mobile app team needs to show one product on its own page. Right now they have to download the whole product list to find it. Can you add **`GET /products/{id}`** to orders? It should return that one product, or **404** if there's no product with that ID. With a test, please.

This is how work arrives on a team: a small, clear task, with a reason.

Start a branch:
```
git checkout -b get-one-product
```

### Write the code

Open `services/orders/main.py`. Find `list_products`, and add a new endpoint just below it. You've seen everything you need already:
- `@app.get("/orders/{order_id}")` shows how to take an ID from the address;
- `place_order` shows how to look up a product in `PRODUCTS`, and how to answer 404.

Try it yourself first. If you're stuck, open the hint.

<details><summary>Hint: the code</summary>

```python
@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = PRODUCTS.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail=f"no product with id {product_id}")
    return product
```
</details>

### Try it

Run orders on its own, the same way as in Part 4:
```
cd services/orders
uv run --env-file .env uvicorn main:app --port 8000 --reload
```
In your second terminal:
```
curl http://localhost:8000/products/2
curl -i http://localhost:8000/products/999
```
The first gives you one product; the second, **404**. Stop orders with **Ctrl+C**.

### Write the test

Open `services/orders/test_main.py`, and add two tests at the end: one that asks for a product that exists, and one for a product that doesn't. Look at `test_lists_products` and `test_unknown_product` for the pattern.

<details><summary>Hint: the tests</summary>

```python
def test_gets_one_product():
    r = client.get("/products/2")
    assert r.status_code == 200
    assert r.json()["id"] == 2


def test_gets_a_missing_product():
    r = client.get("/products/999")
    assert r.status_code == 404
```
</details>

Run them all:
```
uv run pytest
cd ../..
```

**You'll see something like:**
```text
test_main.py ........                                                    [100%]
============================== 8 passed in 0.30s ===============================
```
Six tests that were there before, and your two. Every old test still passing means your change didn't break anything.

---

## 18. Write down how it works

Open `ARCHITECTURE.md` at the top of your repo. Fill in each section, in your own words, about the system as it is today: orders, payments, the database, and how they're connected. Use what you learned in Part 5, step 15.

Write it for a new teammate joining next week: they should understand the system in five minutes. A simple text diagram is fine. Be honest under **What's missing**: every gap there is a future task.

---

## 19. Send it

```
git add services/orders ARCHITECTURE.md
git commit -m "Add GET /products/{id}, and describe the architecture"
git push -u origin get-one-product
```
On GitHub, open the pull request. In the description, say **what** you changed and **why**: *"Adds GET /products/{id}, so the mobile app can show one product. Returns 404 for unknown IDs. Tested."* Then merge it, delete the branch, and back on your laptop: `git checkout main`, `git pull`.

---

## Done?

When everything in [By the end of this week](README.md#by-the-end-of-this-week-youll-have) is ticked, your repo has:
- `services/skeleton`, with its test and Dockerfile;
- `services/orders` and `services/payments`, with their Dockerfiles, and your new endpoint and tests;
- `compose.yaml`, and `*.db` in `.gitignore`;
- `ARCHITECTURE.md`, filled in;
- four merged pull requests this week.

Your repo is checked automatically every time you push, so as soon as it's all there, week 2 is done.

**Next week:** every one of those tests will run automatically, on every pull request, before anything reaches `main`. 🎉
