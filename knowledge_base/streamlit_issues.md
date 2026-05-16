# Streamlit Issues

## Problem
missing ScriptRunContext

## Cause
Streamlit app executed using python instead of streamlit command.

## Solution

```bash
streamlit run app/streamlit_app.py
```

---

## Problem
Streamlit app crashes during import

## Cause
Test code executes during imports.

## Solution

```python
if __name__ == "__main__":
```

---

## Problem
Port 8501 already in use

## Cause
Another Streamlit instance already running.

## Solution

```bash
streamlit run app/streamlit_app.py --server.port 8502
```

---

## Problem
Session state not updating

## Cause
State variables not initialized properly.

## Solution
Initialize session state before usage.

---

## Problem
UI not refreshing

## Cause
Cached old Streamlit session.

## Solution
Restart Streamlit server completely.