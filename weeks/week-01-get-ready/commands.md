# Week 1: your commands

The middle column is each command's official description, linked to its documentation.

| Command | Official description | In plain words |
|---|---|---|
| **Git** |  |  |
| `git clone URL` | [Clone a repository into a new directory](https://git-scm.com/docs/git-clone) | download a repo to your laptop |
| `git status` | [Show the working tree status](https://git-scm.com/docs/git-status) | what has changed? |
| `git diff` | [Show changes between commits, commit and working tree, etc](https://git-scm.com/docs/git-diff) | exactly which lines changed? |
| `git add FILE` | [Add file contents to the index](https://git-scm.com/docs/git-add) | pick a change for the next commit |
| `git commit -m "message"` | [Record changes to the repository](https://git-scm.com/docs/git-commit) | save a snapshot, with a message |
| `git log --oneline` | [Show commit logs](https://git-scm.com/docs/git-log) | the history, newest first |
| `git push` | [Update remote refs along with associated objects](https://git-scm.com/docs/git-push) | send your commits to GitHub |
| `git fetch` | [Download objects and refs from another repository](https://git-scm.com/docs/git-fetch) | see what's new on GitHub, without changing your files |
| `git pull` | [Fetch from and integrate with another repository or a local branch](https://git-scm.com/docs/git-pull) | get the latest from GitHub |
| `git checkout -b NAME` | [Switch branches or restore working tree files](https://git-scm.com/docs/git-checkout) | make a new branch, and switch to it |
| `gh auth login` | [Authenticate with a GitHub host](https://cli.github.com/manual/gh_auth_login) | sign in to GitHub from the terminal |
| **Docker** |  |  |
| `docker run` | [Create and run a new container from an image](https://docs.docker.com/reference/cli/docker/container/run/) | start a container (`-it --rm -v "${PWD}:/work" -w /work ubuntu` for this week's Ubuntu) |
| `docker ps -a` | [List containers](https://docs.docker.com/reference/cli/docker/container/ls/) | list your containers, stopped ones too |
| **Linux** |  |  |
| `pwd` | [print name of current/working directory](https://manpages.ubuntu.com/manpages/noble/man1/pwd.1.html) | where am I? |
| `ls` | [list directory contents](https://manpages.ubuntu.com/manpages/noble/man1/ls.1.html) | what's here? |
| `cd folder`, `cd ..` | [Change the current working directory](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html) | move into a folder, or up one |
| `mkdir folder` | [make directories](https://manpages.ubuntu.com/manpages/noble/man1/mkdir.1.html) | make a folder |
| `echo "text" > file` | [display a line of text](https://manpages.ubuntu.com/manpages/noble/man1/echo.1.html) | write text into a file |
| `cat file` | [concatenate files and print on the standard output](https://manpages.ubuntu.com/manpages/noble/man1/cat.1.html) | show a file |
| `cp` | [copy files and directories](https://manpages.ubuntu.com/manpages/noble/man1/cp.1.html) | copy |
| `mv` | [move (rename) files](https://manpages.ubuntu.com/manpages/noble/man1/mv.1.html) | move or rename |
| `rm` | [remove files or directories](https://manpages.ubuntu.com/manpages/noble/man1/rm.1.html) | delete (no recycle bin!) |
| `grep WORD file` | [print lines that match patterns](https://manpages.ubuntu.com/manpages/noble/man1/grep.1.html) | show only the lines containing WORD |
| `command \| wc -l` | [print newline, word, and byte counts for each file](https://manpages.ubuntu.com/manpages/noble/man1/wc.1.html) | count the lines a command prints |
| `apt install -y vim` | [command-line interface](https://manpages.ubuntu.com/manpages/noble/man8/apt.8.html) | install software on Ubuntu (run `apt update` first) |
| `vim file` | [Vi IMproved, a programmer's text editor](https://manpages.ubuntu.com/manpages/noble/man1/vim.1.html) | edit a file in the terminal (`i` type, `Esc` stop, `:wq` save and quit, `:q!` quit without saving) |
| `tail -f file` | [output the last part of files](https://manpages.ubuntu.com/manpages/noble/man1/tail.1.html) | watch a log as it grows (**Ctrl+C** to stop) |
| `bash script.sh` | [Bash manual](https://www.gnu.org/software/bash/manual/bash.html) | run a script |
| `exit` |  | leave the container |

[Back to Week 1](README.md)
