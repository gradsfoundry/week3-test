# Part 1: Your tools

[Week 1](README.md) › Part 1 of 6

**In this part:** Install VS Code and Git, create your GitHub account, and get your repo onto your laptop.

---

## 1. VS Code

📖 **Official docs:** [Getting started with VS Code](https://code.visualstudio.com/docs/getstarted/getting-started), and [the terminal in VS Code](https://code.visualstudio.com/docs/terminal/basics).

**What it is:** *"Visual Studio Code is a code editor for any language."* ([VS Code docs](https://code.visualstudio.com/docs/getstarted/what-is-vscode))

**Simply:** the free app where you'll write code, and run commands in its built-in **terminal**.

**Install it:** [code.visualstudio.com](https://code.visualstudio.com/). The default options are fine.

**Try it:** open VS Code, then open the terminal: **Terminal → New Terminal**. A panel opens at the bottom, with a blinking cursor.

This is the **terminal**. You type a command, press **Enter**, and the computer answers. Everything in this guide that's in a grey box is a command to type here.

Why type commands, when you could click? Commands are **fast**, they're **exact**, and you can **save them and run them again**, or let a machine run them for you. Servers don't have a mouse. Most of an engineer's tools work this way.

---

## 2. A GitHub account

📖 **Official docs:** [Getting started with GitHub](https://docs.github.com/en/get-started/start-your-journey).

**What it is:** *"GitHub is a platform that supports your entire software development process, from planning work to deploying and operating software."* ([GitHub Docs](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git))

**Simply:** GitHub keeps your code online, so your team can share it, review it, and agree what goes in. Anyone you share your link with can see what you've built.

**You're reading this guide on GitHub right now**, in a repo we made for you. To work in it, you need your own GitHub account.

**Sign up:** [github.com/signup](https://github.com/signup), with your **personal email**. (Already have an account? You can use it.)

- **Choose your username with care:** employers will see it. Your name works well, for example `demo-grad`.
- GitHub emails you a code to check it's you.
- It may ask you to set up **two-factor authentication**: a code from an app on your phone each time you sign in. Follow its steps; it keeps your account safe.

**Then email your GitHub username to [admin.gradsfoundry@gmail.com](mailto:admin.gradsfoundry@gmail.com).** We'll give you access to your repo, and GitHub will email you an invitation (step 4). Carry on with step 3 while you wait.

---

## 3. Git

📖 **Official docs:** [*Pro Git*](https://git-scm.com/book/en/v2), Git's official book (free).

**What it is:** *"Git is a version control system that tracks changes to files."* ([GitHub Docs](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git))

**Simply:** Git keeps the history of your code: what changed, who changed it, and when. You can go back to any earlier version, and work with others without overwriting each other. Git runs on your laptop; GitHub keeps a copy online for your team.

**Install it:** [git-scm.com/downloads](https://git-scm.com/downloads). The default options are fine.

**Check it:** close VS Code, open it again, and in the terminal type:
```
git --version
```

**You'll see something like:**
```text
git version 2.47.1.windows.1
```
Any version number means it works.

**Tell Git who you are.** Use the **same email** as your GitHub account:
```
git config --global user.name "Demo Grad"
git config --global user.email "your.email@gmail.com"
```
You do this once per laptop. Git writes your name and email into every snapshot you save, so everyone can see who made each change.

---

## 4. Your repo

📖 **Official docs:** [About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories), and the [GitHub CLI manual](https://cli.github.com/manual/).

**What it is:** a repository is *"a place where you can store your code, your files, and each file's revision history."* ([GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories))

**Simply:** a project folder, with its whole history. One copy is on GitHub, shared by the team; your **clone** is on your laptop, where you work.

Yours has been made for you:

**https://github.com/gradsfoundry/week3-test**

It's **public**: anyone with the link can read it, which is how you'll show your work to others. But **only you can change it**. That's why you need the invitation below.

### Accept the invitation

GitHub has emailed you: *"invited you to collaborate on gradsfoundry/week3-test"*. Click **View invitation → Accept**. (Or open https://github.com/gradsfoundry/week3-test/invitations while signed in to GitHub.)

### Sign in to GitHub from the terminal

Your laptop needs to prove to GitHub that it's you, before Git can save your work there. **GitHub CLI** (`gh`) is GitHub's own tool for the terminal, and it handles that sign-in.

**Install it:** [cli.github.com](https://cli.github.com/). The default options are fine. Then close VS Code completely and open it again.

**Sign in:**
```
gh auth login
```
It asks a few questions. Use the arrow keys and **Enter**:
1. **Where do you use GitHub?** → `GitHub.com`
2. **Preferred protocol?** → `HTTPS`
3. **Authenticate Git with your GitHub credentials?** → `Yes`
4. **How would you like to authenticate?** → `Login with a web browser`

It shows a one-time code, like `ABCD-1234`. Press **Enter**: your browser opens. Type the code, click **Continue**, then **Authorize**.

**Check it:**
```
gh auth status
```

**You'll see something like:**
```text
✓ Logged in to github.com account demo-grad
```
(It shows your own username.) That's it: from now on, `git push` and `git pull` work without asking for a password.

### Get it onto your laptop

In the VS Code terminal:
```
cd ~
git clone https://github.com/gradsfoundry/week3-test.git
cd week3-test
code .
```
- `git clone`: *"Clone a repository into a new directory"*. It downloads the repo onto your laptop, with its whole history.
- `cd`: *"Change the current working directory"*. It moves you into a folder.
- `code .` opens this folder (`.` means "this folder") in VS Code.

A new VS Code window opens with your repo: you'll see `README.md` and the `weeks` folder, with this guide inside. Open a terminal there too (**Terminal → New Terminal**) and keep working in this window.

---

✅ **Part 1 done.** Next: **[Part 2: Save and share your work](2-save-and-share.md)** →
