"""Seed data script for testing."""

import sys
import os
from decimal import Decimal
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal
from app.models.balance import UserBalance


def seed_data():
    """Insert sample balance data."""
    db = SessionLocal()

    try:
        # Sample users with different balance states
        sample_data = [
            {
                "accountId": 1001,
                "userId": "2000000000",
                "balance": Decimal("1500.50"),
                "giftBalance": Decimal("100.00"),
                "frozeBalance": Decimal("200.00"),
                "canFetchBalance": 1,
            },
            {
                "accountId": 1002,
                "userId": "2000000001",
                "balance": Decimal("2500.75"),
                "giftBalance": Decimal("50.00"),
                "frozeBalance": Decimal("0.00"),
                "canFetchBalance": 1,
            },
            {
                "accountId": 1003,
                "userId": "2000000002",
                "balance": Decimal("0.00"),
                "giftBalance": Decimal("0.00"),
                "frozeBalance": Decimal("500.00"),
                "canFetchBalance": 0,  # Cannot fetch balance
            },
            {
                "accountId": 1004,
                "userId": "2000000003",
                "balance": Decimal("10000.00"),
                "giftBalance": Decimal("1000.00"),
                "frozeBalance": Decimal("100.00"),
                "canFetchBalance": 1,
            },
            {
                "accountId": 1005,
                "userId": "2000000004",
                "balance": Decimal("50.25"),
                "giftBalance": Decimal("10.00"),
                "frozeBalance": Decimal("0.00"),
                "canFetchBalance": 1,
            },
        ]

        for data in sample_data:
            # Check if user already exists
            existing = (
                db
                .query(UserBalance)
                .filter(UserBalance.userId == data["userId"])
                .first()
            )

            if not existing:
                balance = UserBalance(**data)
                db.add(balance)
                print(f"Added user: {data['userId']}")
            else:
                print(f"User already exists: {data['userId']}")

        db.commit()
        print("Seed data inserted successfully!")

    except Exception as e:
        db.rollback()
        print(f"Error inserting seed data: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
