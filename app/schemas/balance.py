"""Pydantic schemas for balance API."""

from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime


class BalanceResult(BaseModel):
    """Balance result data structure."""

    accountId: int
    balance: Decimal
    giftBalance: Decimal
    canFetchBalance: int
    frozeBalance: Decimal

    class Config:
        json_encoders = {Decimal: lambda v: float(v) if v else 0.0}


class BalanceResponse(BaseModel):
    """Standard balance API response."""

    result: Optional[BalanceResult] = None
    isSuccess: bool
    errorCode: int
    operationId: str
    message: Optional[str] = None

    class Config:
        json_encoders = {Decimal: lambda v: float(v) if v else 0.0}


class ErrorResponse(BaseModel):
    """Error response structure."""

    result: Optional[BalanceResult] = None
    isSuccess: bool = False
    errorCode: int
    operationId: str
    message: str
