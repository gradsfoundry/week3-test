# Part 2: Save and share your work

[Week 1](README.md) › Part 2 of 6

**In this part:** Save snapshots of your work with Git, send them to GitHub, and get changes back.

---

## 5. Save a change: status, diff, add, commit

📖 **Official docs:** [*Pro Git*: recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository), and [writing Markdown on GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).

**What it is:** *"A commit, or "revision", is an individual change to a file (or set of files)."* ([GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary))

**Simply:** a saved snapshot of your work, with a short message. Saving a file isn't enough: it only goes into the history when you commit it.

This is what you'll do many times a day: **change → add → commit**. Two commands help you along the way: `git status` (what has changed?) and `git diff` (exactly which lines?).

**Make a new file.** In VS Code, create a file called `notes.md` in your repo (right-click in the panel on the left → **New File**). Type this, and save (**Ctrl+S**):
```
# My notes for week 1
```
`.md` files are **Markdown**: *"an easy-to-read, easy-to-write language for formatting plain text"* ([GitHub Docs](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/about-writing-and-formatting-on-github)). A line starting with `#` is a heading. Your repo's `README.md` is written in Markdown too.

**See what changed:**
```
git status
```

**You'll see:**
```text
Untracked files:
        notes.md
```
**Untracked** means "Git sees this file, but it isn't in the history yet".

**Save a snapshot:**
```
git add notes.md
git commit -m "Start my week 1 notes"
```
- `git add`: *"Add file contents to the index"*. The **index** is Git's list of changes for your next snapshot, so `git add` picks which changes go in.
- `git commit`: *"Record changes to the repository"*. It saves the snapshot, with a short message saying **what** you changed.

**Change it, and see exactly what changed.** Add a new line at the end of `notes.md`, and save:
```
- Git saves snapshots of my work.
```
(A line starting with `- ` is a list item. In Markdown, lines next to each other are joined into one, so start each note with `- ` to keep it on its own line.)

Then:
```
git status
git diff
```
`git status` now says `modified: notes.md`. `git diff` shows exactly which lines changed: `+` for added, `-` for removed. (Press **q** to close it if it fills the screen.)
```
git add notes.md
git commit -m "Add what I learned about Git"
```

**See your history:**
```
git log --oneline
```

**You'll see something like:**
```text
4f2a91c (HEAD -> main) Add what I learned about Git
9b1c3e0 Start my week 1 notes
a03b7de Welcome
```
Newest first. Each line is a commit. The oldest one is ours: it's how your repo was made.

(If Git ever prints a warning about **LF** or **CRLF**, ignore it. It's about how Windows ends lines of text.)

**A good commit message** says what the change does, in a few words: "Add about me", "Fix the order total". Not "update", "changes" or "stuff". Your team reads these messages to understand the history.

---

## 6. Send it to GitHub: push

📖 **Official docs:** [*Pro Git*: working with remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes).

**What it is:** *"To push means to send your committed changes to a remote repository on GitHub.com."* ([GitHub glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary))

**Simply:** your commits stay on your laptop until you push them. **Push** sends your work to GitHub; **pull** brings everyone else's work down to you.

Send yours to GitHub:
```
git push
```
You signed in with `gh auth login` in step 4 ([Part 1](1-your-tools.md)), so it just works. (If it ever asks for a password, run `gh auth login` again.)

Open https://github.com/gradsfoundry/week3-test and refresh. `notes.md` is there, and your commits are in the history (click **commits**).

Do one more round on your own: add a few notes about your day to `notes.md`, each on its own line starting with `- `, then **add → commit → push**. Check it appears on GitHub.

### Get changes from GitHub: fetch and pull

The code on GitHub can change without you: a teammate pushes, or someone edits on the website. Try it. On github.com, open `notes.md` in your repo, click the ✏️ (**Edit**), add a line `- Edited on GitHub.`, and click **Commit changes**.

Your laptop doesn't know yet. Ask GitHub what's new:
```
git fetch
git status
```

**You'll see something like:**
```text
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
```
`git fetch`: *"Download objects and refs from another repository"*. Simply: it downloads what's new on GitHub, **without changing your files**. Now Git knows two versions:
- `main`: your branch, as it is on your laptop
- `origin/main`: the same branch, as it is on GitHub (`origin` is *"the default name Git gives to the server you cloned from"*, here your repo on GitHub)

**See what's coming, before you take it:**
```
git diff main origin/main
```

**You'll see:**
```text
+- Edited on GitHub.
```
The `+` means "this line will be added". (Press **q** to close it if it fills the screen.)

**Now take the change:**
```
git pull
```

**You'll see:**
```text
Fast-forward
 notes.md | 1 +
```
Look at `notes.md` in VS Code: the new line is there. `git pull` is **fetch, then bring the changes into your files**.

Most days you'll just run `git pull`, especially before you start new work.

---

✅ **Part 2 done.** Next: **[Part 3: Branches and pull requests](3-branches-and-pull-requests.md)** →
