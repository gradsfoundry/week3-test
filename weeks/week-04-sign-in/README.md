# Week 4: Customers sign in

> **From:** Kavya, Team lead
>
> Hi Demo, every change is tested and stored automatically now. Great work.
>
> Next problem: right now, **anyone** can place an order, and anyone can look at **anyone's** order, just by guessing its number. Before we go live, that has to change. Customers must sign in, and see only their own orders.
>
> We won't write our own login system: we'll use **Keycloak**, an open-source sign-in service used by companies everywhere. And the web team has given us the shop's web page, so you'll see the whole thing working in a browser.
>
> Kavya

## Your team

| | |
|---|---|
| **Kavya** | Team lead. Sets your task each week. |
| **Arun** | Your teammate. Works on the same services as you. |
| **You** | Engineer on the Cloud Native Platform team, working on orders and payments. |

## This week's task

By the end of the week:
- **Keycloak** runs with the rest of the system, with two test customers;
- you can get a **token** for a user, and explain what's inside it;
- **orders checks the token** on every request: customers see only their own orders;
- the **web shop** runs too: customers sign in in the browser, and place orders;
- you've fixed a security bug, with a test, through a pull request.

## How this week works

Same as before: a small version first, then the real one. Each step starts with 📖 **Official docs**, then **What it is** and **Simply**, then you do it.

**Time:** about 12 hours. A good pace is about 2½ hours a day:

| Day | Part |
|---|---|
| 1 | [Part 1: Sign-in, and Keycloak](1-sign-in-and-keycloak.md): OAuth 2.0, OpenID Connect, JWT |
| 2 | [Part 2: Your first token](2-your-first-token.md): what's inside a JWT, and checking one in the skeleton |
| 3 | [Part 3: Orders checks who's asking](3-orders-checks-who-is-asking.md) |
| 4 | [Part 4: The web shop](4-the-web-shop.md): signing in in the browser |
| 5 | [Part 5: The week's incidents](5-incidents.md): a security bug, and an expired token |

**Stuck?** Copy the exact error message into a search engine or an AI assistant. That's what engineers do first, every day.

## By the end of this week you'll have

- [ ] Keycloak running in Compose, with the `shop` realm
- [ ] a token for a user, and know what `iss` and `exp` mean
- [ ] the skeleton's `/me` endpoint checking a token
- [ ] orders accepting only signed-in customers, each seeing only their own orders
- [ ] the web shop running: signed in as a customer, ordered, signed out
- [ ] fixed the "see someone else's order" bug, with a test, through a pull request
- [ ] `ARCHITECTURE.md` updated: how a request proves who's asking

---

👉 **Start here: [Part 1: Sign-in, and Keycloak](1-sign-in-and-keycloak.md)**
