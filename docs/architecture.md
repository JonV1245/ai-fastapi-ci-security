# Architecture Notes

## Overview
This project is a minimal FastAPI service designed to demonstrate an end-to-end engineering workflow:
- clean project structure
- automated testing and linting
- security scanning in CI
- documentation and reproducibility

## Components
- **API layer:** FastAPI app (`app/main.py`)
- **Routers:** modular endpoints (`app/routers/*`)
- **Tests:** Pytest + FastAPI TestClient (`tests/*`)
- **CI:** GitHub Actions workflow (`.github/workflows/ci.yml`)

## Threat model (high level)
**Assets:** source code, credentials/secrets, dependencies, and customer data.

**Common risks & mitigations:**
- **Hardcoded secrets** → Gitleaks scan in CI; `.env` ignored; `.env.example` provided.
- **Vulnerable dependencies** → pip-audit runs in CI.
- **Unsafe code patterns** → Bandit runs in CI.
- **Regression bugs** → tests run in CI.

## What I would add next (if expanding)
- Persist data with SQLite/Postgres + SQLAlchemy
- Add auth (JWT) + rate limiting
- Add structured logging + metrics
- Add OpenAPI versioning and request tracing
