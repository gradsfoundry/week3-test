# Part 5: The week's incidents

[Week 4](README.md) › Part 5 of 5

**In this part:** Find and fix a real security bug, with a test. Then see what happens when a token expires, and why that's a good thing.

---

## 10. Incident: a customer can see someone else's order

> **From:** Kavya
>
> Demo, a customer has emailed us: she opened her order's page, changed the number in the address, and saw **another customer's** order, with what they bought and how much they paid. That's a serious privacy problem. Can you find out why, fix it, and make sure it can never come back?

### Reproduce it

Make sure everything's running (`docker compose up -d`), and get fresh tokens:
```
python tools/sign-in.py asha
python tools/sign-in.py ravi
```
Ravi places an order:
```
curl -X POST -H "Content-Type: application/json" -H @token-ravi.txt -d @services/orders/requests/order.json http://localhost:8000/orders
```
Note its `"id"`. Now, as **Asha**, ask for Ravi's order by its number (replace `ID`):
```
curl -H @token-asha.txt http://localhost:8000/orders/ID
```

**You'll see something like:**
```text
{"id":3,"customer":"ravi","product_id":1,"quantity":2,"total":500,"status":"paid"}
```
Ravi's order, shown to Asha. Bug reproduced. (`GET /orders` only listed her own orders, but asking for one order directly skips that check.)

### Find it

Open `services/orders/main.py`, and find `get_order`. Compare it with `list_orders` just above it. `list_orders` checks **whose** orders to return. `get_order` checks that the user is signed in (`Depends(current_user)`), and then never looks at **who** they are.

This kind of bug has a name: **broken access control**. Every user is properly signed in (authentication works), but the service doesn't check what each one is allowed to see (authorization is missing). It's number one on the **OWASP Top 10**, the best-known list of web security risks ([OWASP Top 10](https://owasp.org/Top10/)).

### Fix it, test first

On a new branch:
```
git checkout -b fix-order-access
```
First, write a test that shows the bug. Add this to the end of `services/orders/test_main.py`:
```python


def test_customers_cant_see_each_others_orders():
    signed_in_as(RAVI)
    ravis = place().json()
    signed_in_as(ASHA)
    assert client.get(f"/orders/{ravis['id']}").status_code == 404
```
Run the tests. The new one **fails**, which proves it catches the bug:
```
cd services/orders
uv run pytest
```

**You'll see something like:**
```text
E       AssertionError: assert 200 == 404
E        +  where 200 = <Response [200 OK]>.status_code

FAILED test_main.py::test_customers_cant_see_each_others_orders - AssertionError: assert 200 == 404
========================= 1 failed, 9 passed in 0.33s ==========================
```
Asha got **200** (here's the order) where she should have got **404**.

Now fix `get_order`. A customer may only see an order if it's **theirs**. Try it yourself first: you need one more condition, comparing `order.customer` with `user.username`.

<details><summary>Hint: the fix</summary>

```python
        order = db.get(Order, order_id)
        if order is None or order.customer != user.username:
            raise HTTPException(status_code=404, detail=f"no order with id {order_id}")
        return as_dict(order)
```
</details>

Run the tests again: **10 passed**.

(It answers **404**, "no such order", rather than "not yours", so Asha can't even tell that order exists.)

Rebuild orders, and try the attack again:
```
cd ../..
docker compose up -d --build --force-recreate orders
python tools/sign-in.py asha
curl -H @token-asha.txt http://localhost:8000/orders/ID
```
`--build` rebuilds the orders image with your fix; `--force-recreate` makes sure the running container is really **replaced** by a new one. (Without it, Compose sometimes keeps the old container running, and you'd be testing your old code.)

`{"detail":"no order with id 3"}`. Fixed. Commit, push, and open a pull request:
```
git add services/orders
git commit -m "Customers can only see their own orders"
git push -u origin fix-order-access
```
In the pull request's description, write what was wrong, how you fixed it, and how the test proves it. Wait for green, and merge. Then `git checkout main` and `git pull`.

---

## 11. Incident: "it worked five minutes ago"

Wait more than five minutes after your last `sign-in.py`, then try:
```
curl -H @token-asha.txt http://localhost:8000/orders
```

**You'll see:**
```text
{"detail":"token expired: sign in again"}
```
Nothing's broken: the token's `exp` time has passed, so orders refuses it. Get a new one with `python tools/sign-in.py asha`, and it works again. (The web shop does the same: when it gets a 401, it shows **Sign in** again.)

Why make tokens expire so soon? A token is like a key. If one leaks (into a log, a screenshot, a chat message), whoever finds it can act as that user, but only until it expires. Short-lived tokens limit the damage, just like the `GITHUB_TOKEN` in week 3, which dies when its job ends. Real apps quietly fetch a new token in the background (with a **refresh token**), so customers don't notice.

---

## 12. Update ARCHITECTURE.md

Add **How a request proves who's asking**, in your own words: Keycloak, the token and what's in it, how orders checks it, and how each customer only sees their own orders. Add the web shop and Keycloak to your diagram of the system. Then branch, commit, push, pull request, merge, as usual.

---

## Done?

When everything in [By the end of this week](README.md#by-the-end-of-this-week-youll-have) is ticked, your repo has:
- `keycloak/shop-realm.json`, and Keycloak in `compose.yaml`;
- `tools/sign-in.py`, and `token-*.txt` in `.gitignore`;
- the skeleton's `/me` endpoint;
- the new orders service, with your fix for `get_order` and its test;
- `services/web`, in `compose.yaml` on port 3000;
- `ARCHITECTURE.md`, with **How a request proves who's asking**.

Your repo is checked automatically every time you push, so as soon as it's all there, week 4 is done.

**Next week:** the whole system goes **live on AWS**, so anyone with the link can use it. 🎉
