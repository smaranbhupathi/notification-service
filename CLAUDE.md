# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This project is NOT about completing a production-ready app.
The goal is interview preparation — every phase is designed to teach a specific HLD concept through implementation.

## How to Work With the User

- The user is a backend engineer with 2 years of experience preparing for technical interviews.
- Always explain the "why" behind design decisions, not just the "what".
- When introducing a new concept (caching, queues, rate limiting, etc.), explain:
  1. What problem it solves
  2. How it works at a high level
  3. The tradeoffs involved
  4. How to talk about it in an interview
- Do not rush to code. Discuss design first, get approval, then implement.
- Keep implementations simple and focused on the concept being taught — avoid over-engineering.
- After implementing each phase, summarize what interview questions this phase prepares the user for.

## Tech Stack

- Language: Go
- API Framework: net/http (standard library) or Chi router
- Database: PostgreSQL
- Cache: Redis
- Message Queue: RabbitMQ
- Containerization: Docker + Docker Compose

## Project Phases & Concepts Covered

| Phase | Feature | HLD Concept |
|---|---|---|
| 1 | Core API + DB | REST design, schema design, connection pooling |
| 2 | Async Worker | Message queues, async processing, at-least-once delivery |
| 3 | Retry Logic | Failure handling, dead-letter queues, exponential backoff |
| 4 | Redis Caching | Cache-aside pattern, TTL, cache invalidation |
| 5 | Rate Limiting | Token bucket algorithm, distributed rate limiting |
| 6 | Observability | Health checks, metrics, structured logging |

## Running the Project

```bash
docker-compose up --build       # start all services
docker-compose down             # stop all services
docker-compose logs -f api      # tail API logs
docker-compose logs -f worker   # tail worker logs
```

## Git Workflow

- Commit at the end of each phase with a clear message describing the concept added.
- Branch naming: `phase/1-core-api`, `phase/2-async-worker`, etc.
