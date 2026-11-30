# Part 3: Branches and pull requests

[Week 1](README.md) › Part 3 of 6

**In this part:** Make a change the way teams do: on a branch, through a pull request.

---

## 7. Branch, pull request, merge

📖 **Official docs:** [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests), and [*Pro Git*: branches in a nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).

**What it is:** *"Pull requests are proposals to merge code changes into a project."* ([GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests))

**Simply:** on a team, nobody changes `main` (the main version of the code) directly. You make your change on a **branch**, your own copy. You open a **pull request** so it can be checked. Then you **merge** it into `main`.

### Make a branch and a change

```
git checkout -b add-about-me
```
`git checkout`: *"Switch branches or restore working tree files"*. With `-b`, it makes a new branch and switches you onto it.

Create a file `about-me.md` with a few lines about you: where you studied, what you'd like to build. Save it. Then:
```
git add about-me.md
git commit -m "Add about me"
git push -u origin add-about-me
```
`-u origin add-about-me` sends the new branch to GitHub. You only need it the first time you push a branch.

### Open the pull request

1. Open your repo on github.com. A yellow bar says **add-about-me had recent pushes**. Click **Compare & pull request**.
2. Write a short description: what you changed, and why.
3. Click **Create pull request**.
4. Open the **Files changed** tab. This is what a reviewer sees: every line you added.

### Merge it

1. Click **Merge pull request**, then **Confirm merge**.
2. Click **Delete branch**. Its work is in `main` now.

### Bring your laptop up to date

```
git checkout main
git pull
git log --oneline
```
Your "Add about me" commit is now on `main`, on GitHub and on your laptop.

That's the whole loop that engineers use every day: **branch → change → commit → push → pull request → merge → pull**.

Today you opened and merged your own pull request, so nobody else looked at it. At work, a teammate **reviews** it first: reads the changes, asks questions, suggests fixes. You'll do that with your team from week 5.

---

✅ **Part 3 done.** Next: **[Part 4: Docker](4-docker.md)** →
