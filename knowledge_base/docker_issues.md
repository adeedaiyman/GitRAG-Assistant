# Docker Issues

## Problem
docker command not found

## Cause
Docker not installed.

## Solution
Install Docker Desktop from:
https://www.docker.com/products/docker-desktop/

---

## Problem
Docker daemon not running

## Cause
Docker service stopped.

## Solution
Start Docker Desktop manually.

---

## Problem
Port already allocated

## Cause
Another container using same port.

## Solution

```bash
docker ps
docker stop <container_id>
```

---

## Problem
Image build fails

## Cause
Incorrect Dockerfile or missing dependencies.

## Solution
Verify Dockerfile paths and package installation commands.

---

## Problem
Container exits immediately

## Cause
Application crashes during startup.

## Solution

```bash
docker logs <container_id>
```

Check runtime errors.