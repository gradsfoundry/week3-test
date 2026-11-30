# Welcome aboard, Demo 👋

> Maybe you're in your final year, with placements coming up. Maybe you've graduated, and you're looking for your first job. Either way, you've probably filled in more application forms than you can count. Sat the aptitude tests. Waited for replies that never came. Read job posts asking for *"1–2 years of experience"* for a fresher role, and wondered how you're meant to get experience if nobody will give you the first job.
>
> Maybe you've started to wonder if you're good enough. **You are.** What's missing isn't talent. It's experience: the kind most people only get once they're already inside a company. So that's what we're going to give you.

One question comes up in almost every interview: ***"Tell me about something you've built."*** In a few weeks you'll have a real answer, and you'll be able to show it.

Soon you'll be joining the **Cloud Native Platform team**, building and running the software behind an online store, the way a real team does. It's **hands-on** from the first day: real tasks, real tools, things that break, and you fixing them.

**This repo is yours.** Your guide for every week is here, and everything you build goes here too: your code, your commits, your pull requests. It's public, so you can share the link with anyone, but only you can change it. By the end, it's the proof of what you can do.

## About Grads Foundry

College teaches you the **theory** of building software. Your first job needs the **practice** of it: pick up a task, build it, ship it, watch it break, and fix it. Most graduates only get that experience by luck: an internship, the right contact, the right college. Grads Foundry gives it to you on purpose.

We believe getting into the industry is the harder half of the game. How far you grow once you're in is up to you: your interest, your work, your choices. Our job is getting you through the door.

## Skills aren't capability

Knowing how to crack an egg, measure flour and set a timer are **skills**. Baking a wedding cake from scratch, putting every skill together with the right tools, a full recipe and real time pressure, is a **capability**. Most places teach you to crack eggs. We help you bake the cake.

| What we don't do | What we do |
|---|---|
| Teach one tool or language in depth: a Python course, an AWS course | Use tools to get real work done, and explain each one just enough to use it well |
| Video lectures and quizzes | Real work in your own repo: commits, pull requests, services that run |
| A toy project you build once, then throw away | One system that grows week by week, the way it does at work |
| Tell you exactly what's wrong | Things break, and you find out why, and fix it |
| A completion certificate | Evidence an employer can open in 30 seconds: **this repo** |

## It's not about writing code anymore

AI already writes code faster, and often cleaner, than most of us. What matters now is understanding the **system, end to end**, and that's called **systems thinking**:
- **How the pieces fit together.** Real software is never one program. It's services calling each other, a database, a login, a pipeline, the cloud. Most of the hard problems, and most of the outages, happen where those pieces **join**: the integration.
- **What's safe to ship**, and what a change might break somewhere else.
- **How to fix it when it breaks**, when nobody yet knows which piece is at fault.

AI can hand you a function. It can't own the whole system, or the outcome. That's the part you'll learn here, and it holds up whatever language, tool or AI model comes next.

## Your journey

This is a series of **6 weeks**, each one a step closer to being ready for industry. You'll work on **one system** the whole way through, the software behind an online store, and each week adds something new to it:

| Weeks | What you'll do |
|---|---|
| **1** | **Get ready:** VS Code, Git, Linux, the terminal and bash 👈 *you are here* |
| 2 | Start from a tiny Python service with a health check, then build up to the store's orders and payments services: test every API, and run it all with Docker |
| 3 | CI/CD: check, build and store every change automatically, with GitHub Actions |
| 4 | Add customer sign-in, with Keycloak |
| 5 | Put it live on AWS |
| 6 | Logs, monitoring and a live dashboard, then launch day |
| ⭐ Bonus | **If you're interested, try this:** orders and payments trust each other with a shared secret, a password that never changes. See how to replace it with short-lived identities, so there's no secret to leak (SPIFFE/SPIRE) |

By the end you'll have built, shipped and run a real system, and you'll be able to explain every part of it. That's what you'll show employers.

## What's in this repo

| | |
|---|---|
| `weeks/` | Your guide for each week, one folder per week |

Everything else, you'll add yourself.

## 👉 Start here

**[Week 1: Get ready](weeks/week-01-get-ready/README.md)**
