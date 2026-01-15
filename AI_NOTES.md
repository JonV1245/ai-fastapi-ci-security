# AI-Assisted Development Notes

This repository is intentionally explicit about how AI tools can be used *professionally*:

## Tools
- ChatGPT / Claude / Copilot (any AI coding assistant)

## How AI was used
- Drafted initial endpoint + test scaffolding.
- Proposed CI workflow steps (lint, tests, security scans).
- Generated documentation outlines (architecture, setup).

## How output was verified (what actually matters)
- Ran unit tests locally and in CI.
- Ran Ruff locally to confirm style and import hygiene.
- Ran Bandit locally to confirm no high-confidence findings.
- Confirmed pip-audit runs in CI against requirements.
- Confirmed secret scanning runs in CI.

## Principles
- AI suggestions are treated as a "first draft".
- Everything is validated by automation (tests + security gates).
- No secrets are committed; environment variables are used instead.
