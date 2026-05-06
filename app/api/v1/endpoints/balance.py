"""Balance API endpoints."""

from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.balance_service import BalanceService
from app.repositories.balance_repository import BalanceRepository
from app.schemas.balance import BalanceResponse
from app.exceptions import APIException

router = APIRouter(prefix="/balance", tags=["balances"])


@router.get("", response_model=BalanceResponse)
def get_balance(
    userId: str = Query(
        ...,
        min_length=10,
        max_length=10,
        pattern=r"^\d{10}$",
        description="10-digit user ID (e.g., 2000000000)",
    ),
    db: Session = Depends(get_db),
):
    """Get user balance information.

    Args:
        userId: 10-digit user ID starting from 2000000000.
        db: Database session.

    Returns:
        BalanceResponse with result, isSuccess, errorCode, and operationId.

    Raises:
        InvalidUserIdException: If userId format is invalid.
        UserNotFoundException: If user balance not found.
        BalanceFetchDisabledException: If balance fetching is disabled.
    """
    repository = BalanceRepository(db)
    service = BalanceService(repository)

    balance_data = service.get_user_balance(userId, db)

    return BalanceResponse(**balance_data)
