from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    CheckConstraint,
    Index,
)
from datetime import datetime
from app.database import Base


class UserBalance(Base):
    """User balance model with camelCase field names."""

    __tablename__ = "user_balances"

    id = Column(Integer, primary_key=True, autoincrement=True)
    accountId = Column(Integer, unique=True, nullable=False, index=True)
    userId = Column(String(10), nullable=False, index=True)
    balance = Column(Numeric(20, 2), nullable=False, default=0.00)
    giftBalance = Column(Numeric(20, 2), nullable=False, default=0.00)
    frozeBalance = Column(Numeric(20, 2), nullable=False, default=0.00)
    canFetchBalance = Column(Integer, nullable=False, default=1)
    createdAt = Column(DateTime, nullable=False, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    # Add check constraint for userId format (10 digits)
    # Note: SQLite doesn't support regex in CHECK constraints,
    # so we validate in application layer instead
    __table_args__ = (
        CheckConstraint("length(userId) = 10", name="check_userId_length"),
        Index("idx_userId", "userId"),
    )

    def __repr__(self):
        return f"<UserBalance(userId={self.userId}, accountId={self.accountId})>"
