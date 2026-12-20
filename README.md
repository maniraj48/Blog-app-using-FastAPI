# Blog App using FastAPI

A blog application I am building while learning backend development with FastAPI, following Corey Schafer's [FastAPI Tutorials playlist](https://youtube.com/playlist?list=PL-osiE80TeTsak-c-QsVeg0YYG_0TeyXI).

> **Status:** In progress. Parts 1–14 are implemented, with Part 14 adapted as “Part 14 lite”: secure password-reset tokens and background tasks without an external email service.

## What is built so far

- FastAPI application with Jinja2 HTML pages and a JSON REST API
- Async SQLAlchemy database access with SQLite
- User registration, JWT login, authentication, and authorization
- Post CRUD with ownership checks and pagination
- Profile-picture upload, validation, processing, and deletion
- Frontend forms connected to the API with JavaScript
- Forgot-password, reset-password, and change-password flows
- Single-use, expiring password-reset tokens stored only as SHA-256 hashes
- Password-reset delivery through FastAPI `BackgroundTasks`

## Tech stack

- Python 3.11+
- FastAPI and Starlette
- SQLAlchemy (async) and SQLite
- Pydantic and Pydantic Settings
- Jinja2 templates, Bootstrap, and JavaScript
- JWT authentication and Argon2 password hashing
- uv for dependency management

## Run locally

Clone the repository and move into the project folder:

```bash
git clone https://github.com/maniraj48/Blog-app-using-FastAPI.git
cd Blog-app-using-FastAPI
```

Install the dependencies:

```bash
uv sync
```

Create a local `.env` file from the example and replace the secret key:

```bash
cp .env.example .env
```

Start the development server:

```bash
uv run fastapi dev main.py
```

Then open:

- Home page: http://localhost:8000/
- Login: http://localhost:8000/login
- Forgot password: http://localhost:8000/forgot-password
- Interactive API docs: http://localhost:8000/docs

## Password reset in development

This project intentionally does not connect to Mailtrap, SMTP, or another email provider.

1. Open `/forgot-password` and submit the account email.
2. Look at the terminal running the FastAPI server.
3. Copy the development reset link printed there.
4. Open the link and choose a new password.

The raw token exists only in that link. The database stores only its SHA-256 hash, the token expires after 60 minutes by default, and it is deleted after use. A new reset request invalidates earlier links.

Reset links are printed only when `ENVIRONMENT=development`. Before enabling password reset for public users, replace the console sender in `email_utils.py` with a real email provider and set `ENVIRONMENT` to a non-development value.

## Course progress

- [x] Part 1: Getting Started — Web App + REST API
- [x] Part 2: HTML Frontend — Jinja2 Templates
- [x] Part 3: Path Parameters — Validation and Error Handling
- [x] Part 4: Pydantic Schemas — Request and Response Validation
- [x] Part 5: Adding a Database — SQLAlchemy Models and Relationships
- [x] Part 6: Completing CRUD — Update and Delete
- [x] Part 7: Sync vs Async
- [x] Part 8: Routers — Organizing Routes with APIRouter
- [x] Part 9: Frontend Forms — Connecting JavaScript to the API
- [x] Part 10: Authentication — Registration and Login with JWT
- [x] Part 11: Authorization — Protecting Routes
- [x] Part 12: File Uploads — Image Processing and Storage
- [x] Part 13: Pagination
- [x] Part 14: Password Reset — Tokens and Background Tasks (lite, no email service)
- [ ] Part 15: PostgreSQL and Alembic Migrations
- [ ] Part 16: AWS S3 and Boto3
- [ ] Part 17: Testing the API — Pytest and Mocking
- [ ] Part 18: Deploy to a VPS — Nginx, SSL, and Custom Domain
- [ ] Part 19: Deploy with Docker — Serverless Containers

## Project structure

```text
.
├── main.py             # FastAPI app, HTML page routes, exception handlers
├── auth.py             # Password hashing, JWT, reset-token utilities
├── config.py           # Pydantic settings loaded from .env
├── database.py         # Async SQLAlchemy engine and session dependency
├── email_utils.py      # Development console reset-link sender
├── image_utils.py      # Profile-picture processing
├── models.py           # SQLAlchemy database models
├── schemas.py          # Pydantic request/response schemas
├── routers/            # User and post API routers
├── templates/          # Jinja2 HTML templates
├── static/             # CSS, JavaScript, and default images
├── pyproject.toml      # Project metadata and dependencies
└── uv.lock             # Locked dependency versions
```

## Learning goals

Through this project I am learning how to build a complete backend with FastAPI, including REST APIs, request validation, database modelling, authentication and authorization, file uploads, testing, and deployment.
