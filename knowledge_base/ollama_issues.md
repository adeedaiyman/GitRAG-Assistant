# Ollama Issues

## Problem
Connection refused at localhost:11434

## Cause
Ollama server not running.

## Solution

```bash
ollama run phi3:mini
```

---

## Problem
Model not found

## Cause
Model not downloaded.

## Solution

```bash
ollama pull phi3:mini
```

---

## Problem
Ollama command not recognized

## Cause
Ollama not installed correctly.

## Solution
Install Ollama from:
https://ollama.com/download

---

## Problem
Slow response generation

## Cause
Large model running on low RAM CPU system.

## Solution
Use smaller models like:
- phi3:mini
- tinyllama

---

## Problem
Out of memory error

## Cause
Insufficient RAM for selected model.

## Solution
Close background apps or use lightweight models.