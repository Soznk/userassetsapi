"""Unit tests for balance service."""

import pytest
from unittest.mock import Mock
from decimal import Decimal
from app.services.balance_service import BalanceService
from app.repositories.balance_repository import BalanceRepository
from app.exceptions import (
    InvalidUserIdException,
    UserNotFoundException,
    BalanceFetchDisabledException,
)


@pytest.fixture
def mock_repository():
    """Create a mock repository."""
    return Mock(spec=BalanceRepository)


@pytest.fixture
def service(mock_repository):
    """Create a balance service with mock repository."""
    return BalanceService(mock_repository)


def test_validate_user_id_valid(service):
    """Test validation of valid userId."""
    service.validate_user_id("2000000000")  # Should not raise


def test_validate_user_id_too_short(service):
    """Test validation of userId that is too short."""
    with pytest.raises(InvalidUserIdException) as exc_info:
        service.validate_user_id("12345")
    assert exc_info.value.error_code == 1002


def test_validate_user_id_non_numeric(service):
    """Test validation of non-numeric userId."""
    with pytest.raises(InvalidUserIdException) as exc_info:
        service.validate_user_id("abcdefghij")
    assert exc_info.value.error_code == 1002


def test_validate_user_id_below_range(service):
    """Test validation of userId below minimum range."""
    with pytest.raises(InvalidUserIdException) as exc_info:
        service.validate_user_id("1999999999")
    assert exc_info.value.error_code == 1002


def test_get_user_balance_success(service, mock_repository):
    """Test successful balance retrieval."""
    mock_balance = Mock()
    mock_balance.accountId = 1001
    mock_balance.balance = Decimal("1500.50")
    mock_balance.giftBalance = Decimal("100.00")
    mock_balance.frozeBalance = Decimal("200.00")
    mock_balance.canFetchBalance = 1
    mock_repository.find_by_user_id.return_value = mock_balance

    result = service.get_user_balance("2000000000", Mock())

    assert result["isSuccess"] is True
    assert result["errorCode"] == 0
    assert result["result"]["accountId"] == 1001
    assert len(result["operationId"]) > 0


def test_get_user_balance_not_found(service, mock_repository):
    """Test balance retrieval for non-existent user."""
    mock_repository.find_by_user_id.return_value = None

    with pytest.raises(UserNotFoundException) as exc_info:
        service.get_user_balance("2000000000", Mock())
    assert exc_info.value.error_code == 1001


def test_get_user_balance_fetch_disabled(service, mock_repository):
    """Test balance retrieval when fetching is disabled."""
    mock_balance = Mock()
    mock_balance.canFetchBalance = 0
    mock_repository.find_by_user_id.return_value = mock_balance

    with pytest.raises(BalanceFetchDisabledException) as exc_info:
        service.get_user_balance("2000000000", Mock())
    assert exc_info.value.error_code == 1003
