# Part 3: Into a container

[Week 2](README.md) › Part 3 of 6

**In this part:** Package your skeleton into a Docker image, run it as a container, and see how containers reach each other.

---

## 7. A Dockerfile

📖 **Official docs:** [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), and [docker build](https://docs.docker.com/reference/cli/docker/buildx/build/).

**What it is:** *"A Dockerfile is a text document that contains all the commands a user could call on the command line to assemble an image."* ([Docker Docs](https://docs.docker.com/reference/dockerfile/))

**Simply:** the recipe for your image. In week 1 you ran other people's images (`hello-world`, `ubuntu`). Now you'll make your own, with your service and everything it needs inside.

Start a branch, in your repo:
```
git checkout -b dockerise-skeleton
```

Create `services/skeleton/Dockerfile` (no extension):
```dockerfile
FROM python:3.13-slim
WORKDIR /app
RUN pip install uv
COPY pyproject.toml uv.lock ./
RUN uv sync --no-dev
COPY main.py ./
CMD ["uv", "run", "--no-dev", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

| Line | What it does |
|---|---|
| `FROM python:3.13-slim` | start from an image that already has Python (the *slim* version is smaller) |
| `WORKDIR /app` | work in the folder `/app`, inside the image |
| `RUN pip install uv` | install uv, just as you did on your laptop |
| `COPY pyproject.toml uv.lock ./` | copy in the list of packages |
| `RUN uv sync --no-dev` | install those packages, but not the dev ones (no tests run here) |
| `COPY main.py ./` | copy in your code |
| `CMD [...]` | the command the container runs when it starts: your service, on port 8000 |

**Build the image**, from the top of your repo:
```
docker build -t skeleton services/skeleton
```
- `-t skeleton` names (*tags*) the image `skeleton`.
- `services/skeleton` is the folder with the Dockerfile and the files it copies.

The first build takes a minute, while it downloads Python. Look in Docker Desktop → **Images**: `skeleton` is there.

---

## 8. Run it, and publish a port

```
docker run --rm -p 8000:8000 skeleton
```
In your second terminal:
```
curl http://localhost:8000/health
```

**You'll see:**
```text
{"status":"ok","service":"skeleton"}
```
The same service as in Part 1, but now running inside a container. Press **Ctrl+C** in the first terminal to stop it.

**`-p 8000:8000` publishes a port.** A container is closed off from your laptop by default. `-p LAPTOP:CONTAINER` opens a door: requests to port 8000 on your laptop go to port 8000 in the container. Try a different door:
```
docker run --rm -p 9000:8000 skeleton
```
Now `curl http://localhost:9000/health` works, and port 8000 doesn't. The service inside hasn't changed; only the door has. Press **Ctrl+C**.

**Why `--host 0.0.0.0`?** By default, uvicorn only answers requests from inside its own machine (`127.0.0.1`). Inside a container, that would mean only from inside the container, so the request from your laptop would be cut off with `Connection reset by peer`. `0.0.0.0` means "answer requests from anywhere", which is what a service in a container needs.

---

## 9. Containers talking to each other

📖 **Official docs:** [Networking overview](https://docs.docker.com/engine/network/).

**What it is:** *"Container networking refers to the ability for containers to connect to and communicate with each other, and with non-Docker network services."* ([Docker Docs](https://docs.docker.com/engine/network/))

**Simply:** orders will need to call payments. Two containers on the same Docker **network** can reach each other, using the container's **name** as its address.

Make a network, and start the skeleton on it, named `skeleton`:
```
docker network create shop
docker run --rm -d --name skeleton --network shop skeleton
```
(`-d` runs it in the background, so you get your terminal back.)

Now start a second container on the same network, with curl in it, and call the skeleton **by name**:
```
docker run --rm --network shop curlimages/curl -s http://skeleton:8000/health
```

**You'll see:**
```text
{"status":"ok","service":"skeleton"}
```

**Now try `localhost` from inside that container:**
```
docker run --rm --network shop curlimages/curl -sS http://localhost:8000/health
```

**You'll see:**
```text
curl: (7) Failed to connect to localhost:8000 after 0 ms: Could not connect to server
```
Inside a container, `localhost` means **that container itself**, and nothing is running there. This catches out every engineer at least once: between containers, always use the other container's **name**, never `localhost`.

Clean up:
```
docker stop skeleton
docker network rm shop
```

### Save your work

Commit the Dockerfile, and merge it through a pull request, as in Part 2:
```
git add services/skeleton/Dockerfile
git commit -m "Dockerise the skeleton service"
git push -u origin dockerise-skeleton
```
On GitHub: **Compare & pull request → Create pull request → Merge pull request → Delete branch**. Then `git checkout main` and `git pull`.

---

✅ **Part 3 done.** You understand every piece of a small service now. Next: **[Part 4: The real services](4-the-real-services.md)** →
