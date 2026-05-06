"""Integration tests for balance endpoint."""

import pytest
from decimal import Decimal
from app.models.balance import UserBalance


def test_get_balance_success(client, test_db):
    """Test successful balance retrieval."""
    # Add test data
    balance = UserBalance(
        accountId=2001,
        userId="2000000010",
        balance=Decimal("1000.50"),
        giftBalance=Decimal("50.00"),
        frozeBalance=Decimal("100.00"),
        canFetchBalance=1,
    )
    test_db.add(balance)
    test_db.commit()

    response = client.get("/api/v1/balance?userId=2000000010")
    assert response.status_code == 200
    data = response.json()
    assert data["isSuccess"] is True
    assert data["errorCode"] == 0
    assert data["result"]["accountId"] == 2001
    assert float(data["result"]["balance"]) == 1000.50
    assert float(data["result"]["giftBalance"]) == 50.00
    assert float(data["result"]["frozeBalance"]) == 100.00
    assert data["result"]["canFetchBalance"] == 1
    assert len(data["operationId"]) > 0


def test_get_balance_user_not_found(client):
    """Test balance retrieval for non-existent user."""
    response = client.get("/api/v1/balance?userId=9999999999")
    assert response.status_code == 404
    data = response.json()
    assert data["isSuccess"] is False
    assert data["errorCode"] == 1001
    assert data["result"] is None


def test_get_balance_fetch_disabled(client, test_db):
    """Test balance retrieval when fetching is disabled."""
    balance = UserBalance(
        accountId=2002,
        userId="2000000011",
        balance=Decimal("500.00"),
        giftBalance=Decimal("0.00"),
        frozeBalance=Decimal("0.00"),
        canFetchBalance=0,
    )
    test_db.add(balance)
    test_db.commit()

    response = client.get("/api/v1/balance?userId=2000000011")
    assert response.status_code == 403
    data = response.json()
    assert data["isSuccess"] is False
    assert data["errorCode"] == 1003


def test_get_balance_invalid_user_id_short(client):
    """Test balance retrieval with userId too short."""
    response = client.get("/api/v1/balance?userId=12345")
    assert response.status_code == 422


def test_get_balance_invalid_user_id_non_numeric(client):
    """Test balance retrieval with non-numeric userId."""
    response = client.get("/api/v1/balance?userId=abcdefghij")
    assert response.status_code == 422


def test_get_balance_invalid_user_id_below_range(client):
    """Test balance retrieval with userId below minimum."""
    response = client.get("/api/v1/balance?userId=1999999999")
    assert response.status_code == 400
    data = response.json()
    assert data["isSuccess"] is False
    assert data["errorCode"] == 1002


def test_get_balance_missing_parameter(client):
    """Test balance retrieval without userId parameter."""
    response = client.get("/api/v1/balance")
    assert response.status_code == 422
