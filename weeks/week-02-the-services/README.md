# Week 2: The services

> **From:** Kavya, Team lead
>
> Hi Demo, I hope you enjoyed getting ready in week 1. Welcome to the team! 👋
>
> We build the backend for an online grocery store: the **orders** service takes a customer's order, and the **payments** service charges them. This week you'll get both running on your laptop, and understand how they work, piece by piece.
>
> Don't worry if Python is new to you. We start with the smallest service there is, and build up from there.
>
> Kavya

## Your team

| | |
|---|---|
| **Kavya** | Team lead. Sets your task each week. |
| **Arun** | Your teammate. Works on the same services as you. |
| **You** | Engineer on the Cloud Native Platform team, working on orders and payments. |

## This week's task

By the end of the week, on your laptop:
- the **orders** and **payments** services run together, with a database, with one command;
- you've tested every one of their APIs, and you can explain what happens to an order, from start to finish;
- you've made your first change to the orders service, with a test, through a pull request.

## How this week works

You'll build up, one step at a time: first a tiny service you write yourself, so you understand every piece; then the real services. Each step works the same way as in week 1: 📖 **Official docs**, then **What it is** and **Simply**, then you do it.

**Time:** about 12 hours. A good pace is about 2½ hours a day:

| Day | Part |
|---|---|
| 1 | [Part 1: Your first service](1-your-first-service.md): Python, uv, FastAPI, a health check |
| 2 | [Part 2: Test it](2-test-it.md): pytest, and your first pull request this week |
| 3 | [Part 3: Into a container](3-into-a-container.md): a Dockerfile, ports, containers talking to each other |
| 4 | [Part 4: The real services](4-the-real-services.md): orders and payments, every API tested |
| 5 | [Part 5: Wire it together](5-wire-it-together.md) and [Part 6: Your change](6-your-change.md) |

**Stuck?** Copy the exact error message into a search engine or an AI assistant. That's what engineers do first, every day.

## By the end of this week you'll have

- [ ] Python and uv on your laptop
- [ ] a skeleton service with a health check, and a test for it
- [ ] the skeleton running in a container
- [ ] the orders and payments services running, every API tested
- [ ] orders, payments and a database running together with `docker compose up`
- [ ] your first change to the orders service, merged through a pull request
- [ ] `ARCHITECTURE.md` filled in: how an order flows through the system

---

👉 **Start here: [Part 1: Your first service](1-your-first-service.md)**
