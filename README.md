# FastAPI Template

Mẫu dự án **FastAPI** sẵn sàng cho môi trường production, sử dụng **uv** để quản lý Python/dependencies, **Pydantic v2** cho validation, **OpenAPI 3.1 + Swagger UI**, middleware bảo mật, rate limiting và bộ công cụ chuẩn hóa code cho team.

## Phiên bản công nghệ (từ `pyproject.toml` & `uv.lock`)

- **Python**: `3.12.16` (`.python-version`: `3.12`)
- **FastAPI**: `0.165.0` (`fastapi[standard]>=0.115.0`)
- **Uvicorn**: `0.55.0` (`uvicorn[standard]>=0.32.0`)
- **Pydantic**: `2.14.4` (`pydantic>=2.0`)
- **Pydantic Settings**: `2.16.3` (`pydantic-settings>=2.6.0`)
- **Starlette**: `1.10.0`
- **Mypy**: `2.4.1` (`mypy>=1.13.0`, chế độ `strict = true`)
- **Ruff**: `0.17.6` (`ruff>=0.8.0`)
- **Node.js**: `22` (`.nvmrc`: `22`) cho `husky`, `lint-staged`, `commitlint`, `prettier`

## Cấu trúc thư mục

```text
fastapi_template/
├── src/
│   ├── main.py                 # Entrypoint FastAPI (lifespan, middleware, Swagger)
│   ├── config/
│   │   └── env.py              # Validate biến môi trường fail-fast bằng pydantic-settings
│   ├── common/
│   │   ├── exceptions.py       # Global exception handlers trả về ApiResponse
│   │   ├── logger.py           # Structured JSON logger kèm X-Request-ID
│   │   ├── middleware.py       # Request ID, Security Headers, In-memory Rate Limit
│   │   ├── responses.py        # Generic ApiResponse[T]
│   │   └── security.py         # HTTPBearer (Authorize Bearer JWT)
│   └── modules/
│       ├── health/             # GET /api/health
│       └── example/            # CRUD /api/examples (router, service, schemas, models)
├── .env.example                # Mẫu biến môi trường
├── pyproject.toml              # Cấu hình uv, mypy, ruff
└── package.json                # Scripts dev, build, lint, type-check, husky
```

## Cài đặt & Khởi chạy

1. Tạo file môi trường và cài đặt dependencies:

```bash
cp .env.example .env
uv sync
npm install
```

2. Chạy server ở chế độ phát triển (tự động reload):

```bash
npm run dev
```

3. Truy cập tài liệu API:

- Swagger UI: `http://localhost:3000/docs`
- OpenAPI JSON: `http://localhost:3000/openapi.json` hoặc `http://localhost:3000/docs-json`
- Health Check: `http://localhost:3000/api/health`

## Các lệnh kiểm tra chất lượng

```bash
npm run type-check   # Kiểm tra kiểu tĩnh bằng mypy (strict)
npm run lint         # Kiểm tra lint bằng ruff
npm run format       # Format code bằng ruff & prettier
npm run build        # Biên dịch kiểm tra cú pháp toàn bộ src/
npm run start        # Chạy server production (không reload)
```
