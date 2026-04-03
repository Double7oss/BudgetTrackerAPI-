import os
import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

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


class TestRegister:

    def test_register_success(self):
        response = requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == TEST_USER["email"]
        assert data["fullName"] == TEST_USER["fullName"]
        assert "id" in data
        assert "password" not in data

    def test_register_duplicate_email(self):
        requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
        response = requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
        assert response.status_code == 400
        assert response.json()["detail"] == "Email already registered"

    def test_register_missing_field(self):
        incomplete = {k: v for k, v in TEST_USER.items() if k != "email"}
        response = requests.post(f"{BASE_URL}/auth/register", json=incomplete)
        assert response.status_code == 422


class TestLogin:

    def test_login_success(self):
        requests.post(f"{BASE_URL}/auth/register", json=TEST_USER)
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": TEST_USER["email"], "password": TEST_USER["password"]},
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    def test_login_wrong_password(self):
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": TEST_USER["email"], "password": "wrongpassword"},
        )
        assert response.status_code == 401

    def test_login_unknown_email(self):
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": "nobody@example.com", "password": "whatever"},
        )
        assert response.status_code == 401


class TestHealth:

    def test_root(self):
        response = requests.get(f"{BASE_URL}/")
        assert response.status_code == 200

    def test_health(self):
        response = requests.get(f"{BASE_URL}/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
