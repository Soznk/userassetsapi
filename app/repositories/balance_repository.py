from typing import Optional
from sqlalchemy.orm import Session
from app.models.balance import UserBalance


class BalanceRepository:
    """Repository for balance data access."""

    def __init__(self, db: Session):
        self.db = db

    def find_by_user_id(self, user_id: str) -> Optional[UserBalance]:
        """Find balance by user ID.

        Args:
            user_id: The 10-digit user ID string.

        Returns:
            UserBalance object if found, None otherwise.
        """
        return self.db.query(UserBalance).filter(UserBalance.userId == user_id).first()
