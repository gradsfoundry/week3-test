# Part 4: Docker

[Week 1](README.md) › Part 4 of 6

**In this part:** Install Docker, and run your first container.

---

## 8. Docker

📖 **Official docs:** [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), and the [Docker Desktop docs](https://docs.docker.com/desktop/).

### What Docker is

Docker runs apps in **containers**. **What a container is:** *"A container is a standard unit of software that packages up code and all its dependencies so the application runs quickly and reliably from one computing environment to another."* ([docker.com](https://www.docker.com/resources/what-container/))

**Simply:** Docker packs an app with everything it needs, so it runs the same way on your laptop, a teammate's, or a server. No more "it works on my machine".

**Why we use it this week:** to get a Linux machine (an **Ubuntu container**) in seconds, without changing anything in Windows. Packaging your own service with Docker comes in week 3.

### Docker Desktop

**What it is:** *"Docker Desktop is a one-click-install application for your Mac, Linux, or Windows environment that lets you build, share, and run containerized applications and microservices."* ([Docker Docs](https://docs.docker.com/desktop/))

**Simply:** it runs Docker in the background, and gives you a window to see and manage your containers. **Keep it running** whenever you use `docker` commands.

**Install it:** [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/). You don't need a Docker account: if it asks you to sign in, you can skip it.

**Check it:** open Docker Desktop and wait until the bottom of the window shows **Engine running** (green).

<details><summary>Docker won't start?</summary>

- **"Virtualization support not detected"**: virtualisation is switched off in your laptop's settings (the BIOS). Search the web for your laptop model plus "enable virtualization"; it's a 2-minute fix.
- **"WSL needs updating"**: open a terminal as administrator (Start → type `terminal` → right-click → **Run as administrator**), run `wsl --update`, then open Docker Desktop again.
- **Everything gets slow**: Docker needs memory. Close other programs, especially browser tabs.
</details>

### A quick tour of Docker Desktop

The names can change a little between versions, but you'll always find these:

| Where | What it shows |
|---|---|
| **Containers** (left menu) | Every container on your laptop, and whether it's **Running** or **Exited**. Click one to see its **Logs**: everything it printed. 🗑 deletes it. |
| **Images** (left menu) | Every image you've downloaded. |
| Bottom of the window | Whether the engine is running. |

Keep Docker Desktop open next to VS Code this week. Every time you run a `docker` command, look at what changes in the window.

### Your first container

In the VS Code terminal:
```
docker run hello-world
```

**You'll see:**
```text
Hello from Docker!
This message shows that your installation appears to be working correctly.
```
`docker run`: *"Create and run a new container from an image"*. So Docker downloaded a small **image**, started a **container** from it, the container printed this message, and then it stopped.

Two words to remember:
- **Image:** *"a package of everything a container needs to start"*. Like an app you download.
- **Container:** *"an ordinary process on your computer … that runs in isolation"*. Like that app, opened and running.

([Docker Docs](https://docs.docker.com/learn/content/what-is-a-container/))

```
docker ps -a
```
`docker ps`: *"List containers"*. With `-a` (*all*), it lists stopped ones too.

**Now look in Docker Desktop → Containers.** The same hello-world container is there, **Exited**, with a name Docker made up. The terminal and the window are two ways to look at the same thing. Click it and open **Logs**: it's the message it printed. Then delete it with 🗑.

---

✅ **Part 4 done.** Next: **[Part 5: Linux](5-linux.md)** →
