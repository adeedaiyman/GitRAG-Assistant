# Node.js Issues

## Problem
npm command not found

## Cause
Node.js not installed.

## Solution
Install Node.js from:
https://nodejs.org

---

## Problem
Cannot find module

## Cause
Dependencies not installed.

## Solution

```bash
npm install
```

---

## Problem
Port already in use

## Cause
Another application using same port.

## Solution

```bash
npx kill-port 3000
```

---

## Problem
npm install fails

## Cause
Corrupted node_modules or package-lock.json.

## Solution

```bash
rm -rf node_modules
rm package-lock.json
npm install
```

---

## Problem
SyntaxError unexpected token

## Cause
Unsupported Node.js version.

## Solution
Update Node.js to latest LTS version.