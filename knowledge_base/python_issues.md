# Python Issues

## Problem
ModuleNotFoundError

## Cause
Required package not installed.

## Solution

```bash
pip install -r requirements.txt
```

---

## Problem
Python is not recognized as internal or external command

## Cause
Python not added to PATH.

## Solution
Reinstall Python and enable:
"Add Python to PATH"

---

## Problem
ImportError cannot import name

## Cause
Circular imports or incorrect module names.

## Solution
Check imports and avoid naming files same as libraries.

---

## Problem
Virtual environment not activating

## Cause
Execution policy issue on Windows.

## Solution

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## Problem
pip command not found

## Cause
Python Scripts folder missing in PATH.

## Solution

```bash
python -m pip install <package>
```