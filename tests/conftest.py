import os
import pytest
import requests
from sqlalchemy import create_engine, text

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://budgetuser:budgetpass@localhost:5432/budgettracker")

TEST_USER = {
    "fullName": "Test User",
    "email": "testuser@example.com",
    "password": "strongpassword123",
    "jobeTitle": "Developer",
    "defaultCurrency": "USD",
    "monthlyIncome": 5000,
    "startingBalance": 1000,
    "default_language": "english",
    "phone_number": "+1234567890",
    "date_birth": "1990-01-01",
}


def _truncate_all(engine):
    with engine.begin() as conn:
        conn.execute(text("""
            TRUNCATE TABLE transactions, budgets, accounts, categories, users
            RESTART IDENTITY CASCADE
        """))


@pytest.fixture(scope="session", autouse=True)
def cleanup_db(request):
    """Truncate all tables before and after the entire test session."""
    engine = create_engine(DATABASE_URL)
    _truncate_all(engine)
    print("\n--- DB wiped before tests ---")
    yield
    _truncate_all(engine)
    engine.dispose()
    print("\n--- DB wiped after tests ---")


@pytest.fixture
def auth_token():
    """Register (if needed) and return a valid JWT token."""
    requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": TEST_USER["email"], "password": TEST_USER["password"]},
    )
    return response.json()["access_token"]


@pytest.fixture
def auth_headers(auth_token):
    return {"Authorization": f"Bearer {auth_token}"}
