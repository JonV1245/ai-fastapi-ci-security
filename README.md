# AI-Assisted FastAPI CI/CD + Security Gate

This repo is intentionally small on "business logic" and heavy on **engineering signals**:
- automated tests and linting
- dependency vulnerability scanning
- static security analysis
- secret scanning
- clear docs and reproducible setup

The goal is to show how a junior engineer can **ship safely and fast with AI tools** while still verifying results.

## Tech
- Python 3.11+
- FastAPI + Uvicorn
- GitHub Actions CI
- Ruff (lint)
- Pytest (tests)
- Bandit (static security scan)
- pip-audit (dependency vulnerability scan)
- Gitleaks (secret scanning)

## Run locally (Windows / VS Code)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Open:
- Local Swagger UI: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

## API
- `GET /health`
- Customers CRUD:
  - `GET /customers/`
  - `POST /customers/`
  - `GET /customers/{customer_id}`
  - `PUT /customers/{customer_id}`
  - `DELETE /customers/{customer_id}`

## CI / Security gates
On every push / pull request, GitHub Actions runs:
1) Ruff lint
2) Pytest
3) Bandit scan (`bandit -r app`)
4) Dependency audit via pip-audit
5) Secret scanning via Gitleaks

See: `.github/workflows/ci.yml`.

## Docs
- `docs/architecture.md` — architecture + threat model notes
- `AI_NOTES.md` — how AI tools were used and how output was verified

## Resume bullets (copy/paste)
**AI-Assisted FastAPI CI/CD + Security Gate** | GitHub: `https://github.com/<your-username>/ai-fastapi-ci-security`
- Built a FastAPI service and implemented automated CI in GitHub Actions (tests + lint) on every push/PR.
- Added security gates (dependency vulnerability scanning with pip-audit, static analysis with Bandit, and secret scanning with Gitleaks).
- Documented an AI-assisted development workflow with verification steps (tests, linters, and security scans).
