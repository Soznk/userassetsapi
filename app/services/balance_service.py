"""Balance service layer."""

import re
import uuid
from typing import Dict, Any
from sqlalchemy.orm import Session
from app.repositories.balance_repository import BalanceRepository
from app.exceptions import (
    InvalidUserIdException,
    UserNotFoundException,
    BalanceFetchDisabledException,
)


class BalanceService:
    """Service for balance-related operations."""

    # Pattern for valid userId: exactly 10 digits
    USER_ID_PATTERN = re.compile(r"^\d{10}$")
    MIN_USER_ID = "2000000000"

    def __init__(self, repository: BalanceRepository):
        self.repository = repository

    def validate_user_id(self, user_id: str) -> None:
        """Validate userId format and range.

        Args:
            user_id: The userId string to validate.

        Raises:
            InvalidUserIdException: If userId is invalid.
        """
        if not self.USER_ID_PATTERN.match(user_id):
            raise InvalidUserIdException(user_id, "必须为10位数字")

        if user_id < self.MIN_USER_ID:
            raise InvalidUserIdException(
                user_id, f"userId 必须大于等于 {self.MIN_USER_ID}"
            )

    def get_user_balance(self, user_id: str, db: Session) -> Dict[str, Any]:
        """Get user balance information.

        Args:
            user_id: The 10-digit user ID.
            db: Database session.

        Returns:
            Dictionary containing balance response data.

        Raises:
            InvalidUserIdException: If userId format is invalid.
            UserNotFoundException: If user balance not found.
            BalanceFetchDisabledException: If balance fetching is disabled.
        """
        # Validate userId
        self.validate_user_id(user_id)

        # Query balance
        balance = self.repository.find_by_user_id(user_id)

        if balance is None:
            raise UserNotFoundException(user_id)

        # Check if balance fetching is allowed
        if balance.canFetchBalance == 0:
            raise BalanceFetchDisabledException(user_id)

        # Generate operation ID
        operation_id = str(uuid.uuid4()).replace("-", "")[:32]

        # Build response
        return {
            "result": {
                "accountId": balance.accountId,
                "balance": balance.balance,
                "giftBalance": balance.giftBalance,
                "canFetchBalance": balance.canFetchBalance,
                "frozeBalance": balance.frozeBalance,
            },
            "isSuccess": True,
            "errorCode": 0,
            "operationId": operation_id,
        }
