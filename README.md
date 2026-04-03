# BudgetTracker API

A RESTful API for personal budget management. Users can track their income and expenses across multiple accounts, organize transactions by category, and set spending budgets per category and time period.

---

## What the project does

- **User accounts** — register, log in, manage your profile
- **Accounts** — create multiple accounts (bank, cash, credit card)
- **Categories** — organize spending with custom income/expense categories
- **Transactions** — log money in/out linked to an account and category
- **Budgets** — set spending limits per category for a given period (weekly, monthly, yearly)
- **JWT Authentication** — every endpoint is protected; users can only access their own data

---

## Tech stack

| Layer | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | FastAPI |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.0 |
| Auth | JWT via `python-jose` + `passlib` (bcrypt) |
| Containerization | Docker + Docker Compose |
| Testing | Pytest + Requests |

---

## Project structure

```
BudgetTrackerAPI/
├── app/
│   ├── models/          # SQLAlchemy table definitions
│   │   ├── Base.py      # Shared base model (id, created_at, updated_at)
│   │   ├── User.py
│   │   ├── Account.py
│   │   ├── Category.py
│   │   ├── Transaction.py
│   │   ├── Budget.py
│   │   └── enum.py      # Enums: Currency, AccountType, CategoryType, Period
│   ├── schema/          # Pydantic request/response shapes
│   │   ├── Base.py
│   │   ├── user.py
│   │   ├── account.py
│   │   ├── category.py
│   │   ├── transaction.py
│   │   └── budget.py
│   ├── repositories/    # Raw database queries (no business logic)
│   │   ├── User.py
│   │   ├── Account.py
│   │   ├── Category.py
│   │   ├── Transaction.py
│   │   └── Budget.py
│   ├── services/        # Business logic + ownership checks
│   │   ├── user.py
│   │   ├── account.py
│   │   ├── category.py
│   │   ├── transaction.py
│   │   └── budget.py
│   ├── api/
│   │   └── auth/
│   │       ├── jwt.py     # Token creation, password hashing, auth dependency
│   │       └── router.py  # POST /auth/register, POST /auth/login
│   └── core/
│       └── database.py    # DB engine + get_db session dependency
├── tests/
│   ├── conftest.py        # Shared fixtures + DB cleanup
│   └── test_auth.py       # Auth endpoint tests
├── main.py                # App entrypoint, table creation on startup
├── Dockerfile
├── docker-compose.yml
├── run_tests.sh           # One-command automated test runner
├── requirements.txt
└── .env.example
```

---

## Architecture

The project follows a 3-layer architecture:

```
Router  →  Service  →  Repository  →  Database
```

- **Router** — receives HTTP requests, validates input with Pydantic schemas, returns responses
- **Service** — contains business logic (ownership checks, cross-resource validation)
- **Repository** — executes SQL queries via SQLAlchemy, no logic

---

## Getting started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

### Setup

**1. Clone the repo**
```bash
git clone https://github.com/Double7oss/BudgetTrackerAPI-.git
cd BudgetTrackerAPI-
```

**2. Create your `.env` file**
```bash
cp .env.example .env
```
Edit `.env` and set a strong `SECRET_KEY`.

**3. Start the project**
```bash
docker compose up --build -d
```

The API will be available at `http://localhost:8000`

**4. Explore the API**

Open `http://localhost:8000/docs` in your browser for the interactive Swagger UI.

---

## Auth flow

```
POST /auth/register   →  create account, returns user profile
POST /auth/login      →  returns { access_token, token_type }
```

For protected endpoints, include the token in the header:
```
Authorization: Bearer <access_token>
```

---

## Running tests

A single script starts everything, runs all tests, cleans up the database, then shuts down:

```bash
./run_tests.sh
```

This will:
1. Build and start all Docker containers
2. Wait for the API to be healthy
3. Run the test suite inside a dedicated test container
4. Wipe all test data from the database
5. Stop all containers
6. Print `PASSED` or `FAILED`

---

## Environment variables

| Variable | Description |
|---|---|
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_DB` | Database name |
| `DATABASE_URL` | Full SQLAlchemy connection string |
| `SECRET_KEY` | Secret used to sign JWT tokens |

> Never commit your `.env` file. Use `.env.example` as a template.
