# AGENTS.md

## Overview

- Stack: Python 3.12 (`uv`), FastAPI, Pydantic v2, `pydantic-settings`, Uvicorn, `mypy` (strict), `ruff`.
- Tooling: Node.js 22 (`npm`) for `husky`, `lint-staged`, `commitlint`, and `prettier`.

## Architecture

- `src/main.py`: FastAPI entrypoint with `lifespan` async context manager, middleware stack, `/docs`, `/docs-json`, and `/openapi.json`.
- `src/config/env.py`: Fail-fast `.env` validation via `pydantic-settings`.
- `src/common/`: `ApiResponse[T]`, `RequestIDAndLoggingMiddleware` (JSON logs + `X-Request-ID`), `SecurityHeadersMiddleware`, `InMemoryRateLimitMiddleware`, `HTTPBearer` security scheme, global exception handlers.
- `src/modules/health/`: `GET /api/health`.
- `src/modules/example/`: Full CRUD `/api/examples` (`router.py`, `service.py`, `schemas.py`, `models.py`).

## Coding Standards

- Always use `lifespan` instead of `@app.on_event`.
- Always use `Annotated[...]` for FastAPI `Depends` injection.
- Always use Pydantic v2 `ConfigDict`, `model_dump()`, `model_validate()`, `model_copy()`. Never use `.dict()` or `@validator`.
- Keep functions typed for `mypy --strict`; avoid `Any` where concrete types exist.
- Wrap all API responses in `ApiResponse[T]`.

## Commands

- `npm run dev`: Start development server with reload (`PORT` from `.env` or environment).
- `npm run start`: Start production server without reload.
- `npm run type-check`: Run `uv run mypy src`.
- `npm run lint`: Run `uv run ruff check src`.
- `npm run format`: Format Python (`ruff`) and config/docs (`prettier`).
- `npm run build`: Compile bytecode (`uv run python -m compileall src`).

## Git & Commit Rules

- Conventional Commits enforced via `commitlint` (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`).
- Pre-commit hook runs `lint-staged` (`ruff` + `prettier`).
