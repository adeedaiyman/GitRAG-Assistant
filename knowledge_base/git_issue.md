# Git Issues

## Problem
fatal: remote origin already exists

## Cause
Git remote already configured.

## Solution

```bash
git remote remove origin
git remote add origin <repo_url>
```

---

## Problem
failed to push some refs to GitHub

## Cause
Remote repository contains files not available locally.

## Solution

```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

---

## Problem
Permission denied (publickey)

## Cause
SSH key not configured correctly.

## Solution
Use HTTPS repository URL or configure SSH keys.

---

## Problem
Repository not found

## Cause
Incorrect repository URL or missing permissions.

## Solution
Verify GitHub repository URL and repository access.

---

## Problem
Git is not recognized as internal or external command

## Cause
Git is not installed or PATH variable missing.

## Solution
Install Git from:
https://git-scm.com/downloads