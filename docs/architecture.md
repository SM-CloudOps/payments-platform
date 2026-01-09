# Architecture (Local Dev)

## Overview
This repository defines a local Docker Compose stack for a payments platform.

## Services (current)
- payment-gateway-proxy (Node.js 18)
- fraud-scoring (Python 3.11)
- transaction-ledger (Java 17)
- postgres (PostgreSQL 16)
- redis (Redis 7)

## Network
All containers run on a private Docker network: `internal_net`.

[Client / External]
|
v
+-----------------------+
| payment-gateway-proxy |
+-----------------------+
|
+--------------------+
| |
v v
+----------------+ +---------------------+
| fraud-scoring | | transaction-ledger |
+----------------+ +---------------------+
| |
v v
+----------------+ +---------------------+
| redis | | postgres |
+----------------+ +---------------------+

## Health endpoints (internal)
- payment-gateway-proxy: `http://payment-gateway-proxy:3000/health`
- fraud-scoring: `http://fraud-scoring:8000/health`
- transaction-ledger: `http://transaction-ledger:8080/health`

## Notes
- Services are minimal placeholders to validate container build/run patterns.
- Real application code and contracts (APIs, schemas) will be added next.
