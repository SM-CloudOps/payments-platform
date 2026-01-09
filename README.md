# Payments Platform (Local Dev)

## What this repo contains (current)
- Docker Compose stack for local development
- Services (placeholders for now):
  - payment-gateway-proxy (Node.js 18)
  - fraud-scoring (Python 3.11)
  - transaction-ledger (Java 17)
- Infrastructure:
  - PostgreSQL (postgres:16-alpine)
  - Redis (redis:7-alpine)
  ## Architecture (current - local)

All containers run on a private Docker network: `internal_net`.

```
[Client / External]
        |
        v
+-----------------------+
| payment-gateway-proxy |
+-----------------------+
        |
        +--------------------+
        |                    |
        v                    v
+----------------+   +---------------------+
| fraud-scoring   |   | transaction-ledger |
+----------------+   +---------------------+
        |                    |
        v                    v
+----------------+   +---------------------+
|     redis      |   |       postgres      |
+----------------+   +---------------------+
```


## Prerequisites
- Docker Desktop installed and running
- Docker Compose (included with Docker Desktop)

## Quick start (run everything)
From the project folder:

```bash
docker compose up -d
## Troubleshooting

### Docker commands fail with a Docker Desktop / pipe / engine error
Symptoms (examples):
- Docker engine not reachable
- Errors referencing Docker Desktop engine / pipe paths

Fix:
1. Open Docker Desktop
2. Wait until it shows **Running**
3. Retry:
   ```bash
   docker ps
