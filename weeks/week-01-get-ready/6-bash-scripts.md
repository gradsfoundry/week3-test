# Part 6: Bash scripts

[Week 1](README.md) › Part 6 of 6

**In this part:** Turn commands into scripts, and save them to your repo with a pull request.

---

## 10. Bash scripts

📖 **Official docs:** the [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html).

**What it is:** *"A shell script is a text file containing shell commands."* ([Bash manual](https://www.gnu.org/software/bash/manual/bash.html))

**Simply:** **bash** is the program that runs the commands you type in the Linux terminal. A script saves those commands in a file, so they run the same way every time, can be shared in Git, and can be run by machines.

### Your first script

In VS Code, create a folder `scripts` in your repo, and in it a file **`hello.sh`**:
```bash
#!/usr/bin/env bash
# My first script: says hello.

echo "Hello from my first script!"
```
> ⚠️ **Before you save, look at the bottom-right corner of VS Code.** If it says **CRLF**, click it and choose **LF**. Windows ends lines differently from Linux, and bash can't read Windows line endings. If you forget, bash says `$'\r': command not found`. Switching to LF fixes it.

- The first line, `#!/usr/bin/env bash`, says "run me with bash".
- Lines starting with `#` are **comments**: notes for people. Bash skips them.

Start an Ubuntu container again (same command as in step 9, [Part 5](5-linux.md)) and run it:
```bash
bash scripts/hello.sh
```

**You'll see:**
```text
Hello from my first script!
```

### Give it input: `$1`

Scripts are most useful when you can tell them what to work on. Create **`scripts/greet.sh`**:
```bash
#!/usr/bin/env bash
# Greets whoever you name: bash scripts/greet.sh Demo

name="$1"

if [ -z "$name" ]; then
  echo "Usage: bash scripts/greet.sh NAME"
  exit 1
fi

echo "Hello, $name!"
```

**Run it:**
```bash
bash scripts/greet.sh Demo
bash scripts/greet.sh
```
- `$1` is the first word you type after the script's name. `name="$1"` keeps it in a **variable** called `name`; `$name` uses it.
- `if [ -z "$name" ]` means "if `name` is empty". Then the script explains how to use it, and stops.

### Did it work? Exit codes

Every command finishes with a number, its **exit code**: **0 means it worked**, anything else means it didn't. `exit 1` in your script is how it says "that didn't work". `echo $?` shows the last command's exit code:
```bash
bash scripts/greet.sh Demo
echo $?
bash scripts/greet.sh
echo $?
```
`0`, then `1`. You'll rarely look at this yourself, but machines always do: it's how an automated build knows whether each step worked, and whether to carry on.

### A script that does a job

Each time you start something new, you make the same folders and files. Let a script do it. Create **`scripts/new-project.sh`**:
```bash
#!/usr/bin/env bash
# Makes the folders and files for a new project: bash scripts/new-project.sh NAME

name="$1"

if [ -z "$name" ]; then
  echo "Usage: bash scripts/new-project.sh NAME"
  exit 1
fi

mkdir -p "$name/src"
echo "# $name" > "$name/README.md"
echo "Created $name/ with README.md and src/"
```

**Run it:**
```bash
bash scripts/new-project.sh weekend-plan
ls weekend-plan
```
(`mkdir -p` makes a folder and the folders inside it, in one go.)

That's `mkdir`, `echo`, `>`, a variable, `if` and an exit code, put together into one tool that saves you time. Most scripts at work are just like this, only longer.

You'll also see scripts run as `./hello.sh` instead of `bash hello.sh`. That only works once the file is allowed to run as a program, with `chmod +x hello.sh`. `bash hello.sh` always works, so we use that.

### Save your scripts to GitHub

Still inside the container, delete the practice folders, then leave:
```bash
rm -r practice weekend-plan
exit
```
(`rm -r` deletes a folder and everything in it.)

Now send your scripts through a branch and a pull request, just like step 7 ([Part 3](3-branches-and-pull-requests.md)):
```
git checkout -b add-scripts
git add scripts
git commit -m "Add my first bash scripts"
git push -u origin add-scripts
```

On GitHub: **Compare & pull request → Create pull request → Merge pull request → Delete branch**. Then on your laptop:
```
git checkout main
git pull
```

---

## Done?

When everything in **By the end of this week** is ticked, your repo has your commits, your notes, `about-me.md`, your three scripts, and two merged pull requests.

Your repo is checked automatically every time you push, so as soon as it's all there, week 1 is done.

**Next week you'll join the team and get your first real task.** 🎉

All this week's commands, in one place: **[Your commands](commands.md)**
