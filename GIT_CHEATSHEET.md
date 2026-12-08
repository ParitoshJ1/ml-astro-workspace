# Git Cheatsheet — Daily ML Study Routine

Git tracks your code and notebooks safely so you never lose work and can showcase your projects on GitHub. Your `.gitignore` already blocks large datasets, model weights, and the `ml-astro` virtual environment.

---

## The 4-Command Daily Push Routine

Run these from `D:\ml-astro-workspace` at the end of every study session:

```cmd
git status
git add .
git commit -m "Day 15: Working with CSV files"
git push
```

### What each command does (Plain English)
1. **`git status`** — Shows which files you created or edited, and checks that no huge files slipped in.
2. **`git add .`** — Stages your changed files (puts them in the "box" ready to be saved).
3. **`git commit -m "..."`** — Seals the box with a short label describing what you learned/built today.
4. **`git push`** — Uploads your sealed commits to GitHub so your progress is backed up online.

> **Tip before committing notebooks:** In JupyterLab, click **Kernel -> Restart Kernel and Run All Cells** (or clear giant printed tables/images) so your notebook stays clean and small on GitHub.

---

## Safely Fixing the 3 Most Common Beginner Mistakes

### 1. "Oops, I accidentally staged a huge file (or wrong file)!"
Before committing, unstage the file without deleting it from your PC:
```cmd
git restore --staged path/to/file
```
Or unstage everything you just added:
```cmd
git restore --staged .
```
Then add the file pattern to `.gitignore` if it should never be tracked.

### 2. "Oops, I made a typo in my last commit message!"
If you have **not pushed yet**, rewrite just the last commit message:
```cmd
git commit --amend -m "Day 15: Working with CSV files (fixed)"
```

### 3. "Git rejected my push because GitHub has newer commits (forgot to pull)!"
Pull the remote changes first, replay your local commits cleanly on top, then push:
```cmd
git pull --rebase origin main
git push
```

---

## Daily Mentor Shortcut
At the end of any study session, just tell your AI mentor:
> **"wrap up my day"**

It will check `git status`, verify no large files are staged, suggest a clean commit message, and walk you through running the commands yourself.
