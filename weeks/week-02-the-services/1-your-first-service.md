# Part 1: Your first service

[Week 2](README.md) › Part 1 of 6

**In this part:** Build the smallest service there is, a **health check**, and understand every piece of it.

---

## 1. Python

📖 **Official docs:** [python.org](https://www.python.org/), and [the Python tutorial](https://docs.python.org/3/tutorial/).

**What it is:** *"Python is a programming language that lets you work quickly and integrate systems more effectively."* ([python.org](https://www.python.org/))

**Simply:** the language our services are written in. It's easy to read, and widely used for backend services, automation and data.

**Install it:** [python.org/downloads](https://www.python.org/downloads/). On the installer's first screen, tick **Add python.exe to PATH**, then click **Install Now**. Then close VS Code completely and open it again.

**Check it:**
```
python --version
```

**You'll see something like:**
```text
Python 3.13.1
```
If typing `python` opens the Microsoft Store instead, the box wasn't ticked: run the installer again, choose **Uninstall**, then install again with the box ticked.

---

## 2. pip and uv

📖 **Official docs:** [pip](https://pip.pypa.io/en/stable/), and [uv](https://docs.astral.sh/uv/).

**What it is:** *"Pip is the package installer for Python."* ([pip](https://pip.pypa.io/en/stable/)) And uv is *"An extremely fast Python package and project manager, written in Rust."* ([uv](https://docs.astral.sh/uv/))

**Simply:** a **package** is code someone else wrote that you can use in yours. pip installs packages. uv does the same, much faster, and also keeps track of exactly which packages your project needs. We use uv; many teams still use pip, so you'll meet both.

**Install uv**, using pip:
```
pip install uv
```

**Check it:**
```
uv --version
```

**You'll see something like:**
```text
uv 0.12.2
```

---

## 3. A health check

Every service has a **health check**: a web address that just answers "I'm up". Load balancers and monitoring tools call it all day, to know whether the service is working. It's the smallest useful thing a service can do, so it's where we start.

### Make the project

In VS Code, in your repo, start a branch for this week's first piece of work, then make a folder for the service:
```
git checkout -b add-skeleton
mkdir services
mkdir services/skeleton
cd services/skeleton
uv init --bare
```
`uv init --bare` creates one file, `pyproject.toml`: the project's name, the Python version it needs, and, soon, the packages it uses.

### Add the packages

```
uv add fastapi uvicorn
```

**You'll see something like:**
```text
Creating virtual environment at: .venv
Resolved 15 packages in 8ms
Installed 14 packages in 10ms
```

Three new things appeared:

**A virtual environment (`.venv`)**
- **What it is:** *"The venv module supports creating lightweight "virtual environments", each with their own independent set of Python packages installed in their site directories."* ([Python docs](https://docs.python.org/3/library/venv.html))
- **Simply:** a private folder of packages for this project only, so two projects that need different versions don't clash. uv made it for you. It's listed in your repo's `.gitignore`, so it's never committed: anyone can recreate it.

**FastAPI**
- **What it is:** *"FastAPI is a modern, fast (high-performance), web framework for building APIs with Python based on standard Python type hints."* ([FastAPI](https://fastapi.tiangolo.com/))
- **Simply:** a package for writing **APIs**: you write a Python function, and FastAPI makes it answer at a web address.

**Uvicorn**
- **What it is:** *"Uvicorn is an ASGI web server implementation for Python."* ([Uvicorn](https://uvicorn.dev/))
- **Simply:** the program that **runs** your FastAPI app: it listens for requests, and hands each one to your code. (ASGI is the standard way Python web servers and apps talk to each other.)

uv also wrote `uv.lock`: the **exact** version of every package. Commit it, so everyone on the team gets the same versions.

### Write the code

In VS Code, create `services/skeleton/main.py`:
```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
```
- `from fastapi import FastAPI`: use the FastAPI package.
- `app = FastAPI()`: create your app.
- `@app.get("/health")`: when someone asks for `/health`, run the function below.
- `return {"status": "ok"}`: send this back. FastAPI turns it into **JSON** for you.

### Run it

```
uv run uvicorn main:app --reload
```

**You'll see something like:**
```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```
- `uv run`: run a command using this project's virtual environment.
- `main:app`: the `app` in `main.py`.
- `--reload`: restart automatically each time you save a change.

Your service is running. Leave this terminal as it is.

### If a project uses pip instead

You'll see this in other projects. Nothing to run now:

| With uv | With pip |
|---|---|
| `uv add fastapi uvicorn` | `python -m venv .venv`, activate it, then `pip install fastapi uvicorn` |
| `uv run uvicorn main:app` | activate the virtual environment, then `uvicorn main:app` |
| `pyproject.toml` and `uv.lock` | `requirements.txt` |

---

## 4. Call it: HTTP, ports and curl

📖 **Official docs:** [An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), and the [curl manual](https://curl.se/docs/manpage.html).

Four ideas, then you'll see them all at once:

| | What it is | Simply |
|---|---|---|
| **HTTP** | *"HTTP is an application-layer protocol for transmitting hypermedia documents, such as HTML."* ([MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP)) | how a client and a service talk: the client sends a **request** ("GET `/health`"), the service sends back a **response** (a status, and some data) |
| **Port** | *"For a computer connected to a network with an IP address, a port is a communication endpoint."* ([MDN](https://developer.mozilla.org/en-US/docs/Glossary/Port)) | one computer runs many services; the port number says which one. Yours is `8000`. `localhost` (or `127.0.0.1`) means "this computer" |
| **JSON** | *"a standard text-based format for representing structured data based on JavaScript object syntax."* ([MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON)) | how services send data to each other: names and values, inside `{ }` |
| **curl** | *"command line tool and library for transferring data with URLs"* ([curl.se](https://curl.se/)) | call a web address from the terminal, and see exactly what comes back |

Open a **second terminal** (the **+** at the top right of the terminal panel), and call your service:
```
curl http://localhost:8000/health
```

**You'll see:**
```text
{"status":"ok"}
```
If you see a table with `StatusCode` and `Content` instead, type `curl.exe` in place of `curl`. (Windows has two different commands called curl.)

**Now see the whole response,** with `-i` (*include* the headers):
```
curl -i http://localhost:8000/health
```

**You'll see something like:**
```text
HTTP/1.1 200 OK
date: Mon, 30 Nov 2026 08:54:44 GMT
server: uvicorn
content-length: 15
content-type: application/json

{"status":"ok"}
```
`200 OK` is the **status code**: it worked. Then come the **headers** (facts about the response), a blank line, and the **body** (the data).

**Ask for something that isn't there:**
```
curl -i http://localhost:8000/nope
```
This time it's `404 Not Found`. Three status codes to remember: **200** it worked; **404** no such address; **500** the service itself went wrong.

**Look at your first terminal.** Uvicorn wrote a line for each request:
```text
INFO:     127.0.0.1:55184 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:55186 - "GET /nope HTTP/1.1" 404 Not Found
```
That's a **log**: every service writes one line per request. When something goes wrong, this is where you look first.

### Your service's own docs page

Open **http://localhost:8000/docs** in your browser. FastAPI made this page for you: it lists every address your service answers, and lets you try each one. Click **GET /health → Try it out → Execute**.

### Change it

In `main.py`, change the last line to:
```python
    return {"status": "ok", "service": "skeleton"}
```
Save. In the first terminal, uvicorn notices and restarts (that's `--reload`). Call it again:
```
curl http://localhost:8000/health
```

**You'll see:**
```text
{"status":"ok","service":"skeleton"}
```

Stop the service: click in the first terminal and press **Ctrl+C**.

### Save your work

Go back to the top of your repo, check what changed, and commit:
```
cd ../..
git status
git add services
git commit -m "Add a skeleton service with a health check"
```
`git status` lists `services/`, but not `.venv`: `.gitignore` keeps it out. You'll push and open a pull request at the end of Part 2.

---

✅ **Part 1 done.** Next: **[Part 2: Test it](2-test-it.md)** →
