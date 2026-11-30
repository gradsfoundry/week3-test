# Part 2: Test it

[Week 2](README.md) › Part 2 of 6

**In this part:** Write a test that checks your health check, see it catch a mistake, and send your work through a pull request.

---

## 5. Tests, with pytest

📖 **Official docs:** [pytest](https://docs.pytest.org/), and [testing in FastAPI](https://fastapi.tiangolo.com/tutorial/testing/).

**What it is:** *"The pytest framework makes it easy to write small, readable tests, and can scale to support complex functional testing for applications and libraries."* ([pytest](https://docs.pytest.org/))

**Simply:** a **test** is code that checks your code. You write down what should happen ("`/health` answers 200, with status ok"), and pytest checks it for you, in a second, every time. That's how a team changes code every day without breaking what already works.

(Python also has a built-in testing module, `unittest`. pytest is simpler to write, and runs `unittest` tests too, so we use pytest.)

### Add pytest

Tests are only needed while you build, not when the service runs for customers, so they're added as **dev** (development) packages:
```
cd services/skeleton
uv add --dev pytest httpx
```
(`httpx` is what FastAPI's test client uses to call your app.)

Then add these lines at the end of `pyproject.toml`, and save. They hide a notice from one of the libraries, so your test results stay easy to read:
```toml

[tool.pytest.ini_options]
filterwarnings = ["ignore:Using `httpx` with"]
```

### Write the test

Create `services/skeleton/test_main.py`:
```python
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
```
- `TestClient(app)` calls your app directly, the way `curl` did, but from Python. Nothing needs to be running.
- A test is a function whose name starts with `test_`. pytest finds them by that name, in files whose names start with `test_`.
- `assert` means "this must be true". If it isn't, the test **fails**.

### Run it

```
uv run pytest
```

**You'll see something like:**
```text
collected 1 item

test_main.py .                                                           [100%]

============================== 1 passed in 0.23s ===============================
```
Each `.` is a test that passed.

### Watch it catch a mistake

In `main.py`, change `"ok"` to `"OK"`, save, and run the tests again:
```
uv run pytest
```

**You'll see something like:**
```text
>       assert response.json()["status"] == "ok"
E       AssertionError: assert 'OK' == 'ok'

FAILED test_main.py::test_health - AssertionError: assert 'OK' == 'ok'
============================== 1 failed in 0.15s ===============================
```
pytest shows the exact line that failed, and what it got instead. One wrong letter, caught in a second. Anything that calls your health check, like a load balancer, would have been caught out by it too.

Change `"OK"` back to `"ok"`, save, and run `uv run pytest` once more: **1 passed**.

Remember exit codes from week 1? pytest finishes with **0** when every test passes, and **1** when any fail. That's how, next week, GitHub will run your tests on every change automatically, and know whether to let it in.

---

## 6. Send it through a pull request

Go back to the top of your repo, and commit the test:
```
cd ../..
git add services
git commit -m "Add a test for the health check"
git push -u origin add-skeleton
```

On GitHub: **Compare & pull request**. In the description, say what you added: *"A skeleton service with a health check, and a test for it."* Then **Create pull request → Merge pull request → Delete branch**. Back on your laptop:
```
git checkout main
git pull
```

---

✅ **Part 2 done.** Next: **[Part 3: Into a container](3-into-a-container.md)** →
