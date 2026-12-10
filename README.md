# Blog App using FastAPI

A blog application I am building while learning backend development with FastAPI, following Corey Schafer's [FastAPI Tutorials playlist](https://youtube.com/playlist?list=PL-osiE80TeTsak-c-QsVeg0YYG_0TeyXI).

> **Status:** In progress. I have completed Parts 1–2 of the 19-part course so far.

## What is built so far

- A FastAPI application serving an HTML home page with Jinja2 templates
- Static file serving for CSS and other assets
- Sample blog posts rendered on the home page
- A JSON API endpoint that returns the posts

## Tech stack

- Python 3.11+
- FastAPI
- Jinja2 templates
- HTML and CSS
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

Start the development server:

```bash
uv run uvicorn main:app --reload
```

Then open:

- Home page: http://127.0.0.1:8000/
- Posts page: http://127.0.0.1:8000/posts
- JSON API: http://127.0.0.1:8000/api/posts
- Interactive API docs: http://127.0.0.1:8000/docs

## Course progress

- [x] Part 1: Getting Started — Web App + REST API
- [x] Part 2: HTML Frontend — Jinja2 Templates
- [ ] Part 3: Path Parameters — Validation and Error Handling
- [ ] Part 4: Pydantic Schemas — Request and Response Validation
- [ ] Part 5: Adding a Database — SQLAlchemy Models and Relationships
- [ ] Part 6: Completing CRUD — Update and Delete
- [ ] Part 7: Sync vs Async
- [ ] Part 8: Routers — Organizing Routes with APIRouter
- [ ] Part 9: Frontend Forms — Connecting JavaScript to the API
- [ ] Part 10: Authentication — Registration and Login with JWT
- [ ] Part 11: Authorization — Protecting Routes
- [ ] Part 12: File Uploads — Image Processing and Storage
- [ ] Part 13: Pagination
- [ ] Part 14: Password Reset — Email, Tokens, and Background Tasks
- [ ] Part 15: PostgreSQL and Alembic Migrations
- [ ] Part 16: AWS S3 and Boto3
- [ ] Part 17: Testing the API — Pytest and Mocking
- [ ] Part 18: Deploy to a VPS — Nginx, SSL, and Custom Domain
- [ ] Part 19: Deploy with Docker — Serverless Containers

## Project structure

```text
.
├── main.py          # FastAPI application and routes
├── templates/       # Jinja2 HTML templates
├── static/          # Static assets such as CSS
├── pyproject.toml   # Project metadata and dependencies
└── uv.lock          # Locked dependency versions
```

## Learning goals

Through this project I am learning how to build a complete backend with FastAPI, including REST APIs, request validation, database modelling, authentication and authorization, file uploads, testing, and deployment.
