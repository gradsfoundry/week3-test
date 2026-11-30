# Part 5: Linux

[Week 1](README.md) › Part 5 of 6

**In this part:** Run Ubuntu in a container, and learn the commands you'll use every day.

---

## 9. Linux, inside an Ubuntu container

📖 **Official docs:** [The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners).

**What it is:** *"The Linux command line is a text interface to your computer."* ([Ubuntu tutorial](https://ubuntu.com/tutorials/command-line-for-beginners))

**Simply:** Linux is an operating system, like Windows, and it runs much of the world's servers, the cloud, and your containers. A server has no desktop to click around, so engineers type commands to look around, read logs and fix things.

### Start Ubuntu

**Ubuntu** is a Linux *distribution*: a complete Linux system, ready to use.

In the VS Code terminal, inside your repo folder:
```
docker run -it --rm -v "${PWD}:/work" -w /work ubuntu
```

**You'll see something like:**
```text
root@3f2a1b9c4d5e:/work#
```
The prompt has changed: you're in **Linux** now. Your repo folder is shared into the container as `/work`, so any file you make here also appears in VS Code, and the other way round. (`-it` gives you a terminal inside it; `--rm` throws the container away when you leave.)

### Find your way around

```bash
pwd
ls
```
- `pwd`: *"print name of current/working directory"*. Where am I? Here, `/work`.
- `ls`: *"list directory contents"*. What's in this folder?

```bash
mkdir practice
cd practice
cd ..
```
- `mkdir`: *"make directories"*. It makes a folder. *Directory* is Linux's word for a folder.
- `cd`: *"Change the current working directory"*. It moves into a folder. `cd ..` goes back up one level.

Run `pwd` after each `cd` to see where you are. Getting lost is normal at first; `pwd` always tells you.

### Work with files

```bash
cd practice
echo "learn Linux" > todo.txt
cat todo.txt
```
- `echo`: *"display a line of text"*. With `> file`, the text goes into the file instead of the screen. (`>` **replaces** what's there; `>>` adds to the end.)
- `cat`: *"concatenate files and print on the standard output"*. Simply: it shows what's in a file. (The *standard output* is your screen.)

Look in VS Code: `practice/todo.txt` is there.

```bash
cp todo.txt backup.txt
mv backup.txt old-todo.txt
rm old-todo.txt
```
- `cp`: *"copy files and directories"*.
- `mv`: *"move (rename) files"*. To Linux, moving and renaming are the same thing.
- `rm`: *"remove files or directories"*. **There's no recycle bin**: deleted is gone.

### Edit a file in the terminal: vim

📖 **Official docs:** [vim.org](https://www.vim.org/), and Vim's own tutorial: type `vimtutor` once vim is installed.

**What it is:** *"Vim is a highly configurable text editor built to make creating and changing any kind of text very efficient."* ([vim.org](https://www.vim.org/))

**Simply:** a server has no VS Code, so you edit files in the terminal with vim. Git sometimes opens it too. You only need to open a file, edit, save and quit.

This Ubuntu container is kept small, so it has no editor. Install vim first:
```bash
apt update
apt install -y vim
```
- `apt` is how you install software on Ubuntu: it's Ubuntu's **package manager**. `apt update` gets the latest list of software; `apt install -y vim` installs vim (`-y` answers "yes" for you).

It takes under a minute. When you leave the container, vim goes with it (that's `--rm`), so next time you'd install it again. That's normal for containers. In week 3 you'll learn how to build an image with everything you need already in it.

**Open a file:**
```bash
vim todo.txt
```
Vim has two **modes**, and that's what surprises everyone at first:
- **Normal mode** is where vim starts. Keys are commands, not text.
- **Insert mode** is for typing. Keys type text, like in any editor.

| Press | What it does |
|---|---|
| `i` | start typing (Insert mode) |
| `Esc` | stop typing (back to Normal mode) |
| `:w` then **Enter** | save (*write*) |
| `:q` then **Enter** | quit |
| `:wq` then **Enter** | save and quit |
| `:q!` then **Enter** | quit **without** saving |

**Try it:** press `i`, type `learn vim` and press **Enter**, then press `Esc`, type `:wq` and press **Enter**. Then check it worked:
```bash
cat todo.txt
```
**Stuck in vim?** Press `Esc`, type `:q!` and press **Enter**. That always gets you out.

### Search a log: grep, the pipe, tail

Every service writes a **log**: a file where it notes what it's doing, one line at a time. When something goes wrong, the log is the first place an engineer looks. Real logs have thousands of lines, so you need to find the right ones quickly.

In VS Code, create `practice/app.log` and paste in these lines, the kind a real orders service writes:
```
INFO server started
INFO order 1001 placed
ERROR payment failed for order 1001
INFO order 1002 placed
ERROR database timeout
INFO order 1003 placed
```

**`grep`: *"print lines that match patterns"*.** Simply: it shows only the lines that contain a word.
```bash
grep ERROR app.log
```

**You'll see:**
```text
ERROR payment failed for order 1001
ERROR database timeout
```
Two lines, out of six. In a log of 10,000 lines, that's the difference between minutes and seconds.

**The pipe `|` sends one command's output into the next.** `wc`: *"print newline, word, and byte counts for each file"*; with `-l` it counts just the lines (each line ends in a newline), so together they answer "how many errors?":
```bash
grep ERROR app.log | wc -l
```

**You'll see:**
```text
2
```
Small commands, joined with `|`, to answer a real question: that's how engineers use the terminal.

**`tail`: *"output the last part of files"*.** New lines go at the bottom of a log, so the end is the newest part. With `-f` (*follow*), it keeps watching the file as it grows:
```bash
tail -f app.log
```
Now add a line `ERROR card declined` to `app.log` in VS Code, and save. It appears in the terminal straight away. Press **Ctrl+C** to stop watching. When a service misbehaves, this is often the first command an engineer runs.

### Three habits that save time

- Press **Tab** while typing a file or folder name, and Linux finishes it for you.
- Press **↑** to bring back your last command.
- Add `--help` to any command, and it explains itself: `grep --help`.

### Leave the container

```bash
exit
```
You're back on Windows. In Docker Desktop → **Containers**, your Ubuntu container has gone (that's `--rm`), but your `practice` folder is still in VS Code, because it was in your shared repo folder. **Anything outside `/work` is gone with the container.** That's how containers are meant to work: throw them away, and keep your files.

---

✅ **Part 5 done.** Next: **[Part 6: Bash scripts](6-bash-scripts.md)** →
