"""Custom API exceptions."""


class APIException(Exception):
    """Base API exception."""

    def __init__(self, status_code: int, error_code: int, message: str):
        self.status_code = status_code
        self.error_code = error_code
        self.message = message
        super().__init__(message)


class UserNotFoundException(APIException):
    """Exception raised when user balance is not found."""

    def __init__(self, user_id: str):
        super().__init__(
            status_code=404, error_code=1001, message=f"用户余额信息不存在: {user_id}"
        )


class InvalidUserIdException(APIException):
    """Exception raised when userId format is invalid."""

    def __init__(self, user_id: str, reason: str = ""):
        message = f"userId 参数无效: {user_id}"
        if reason:
            message += f" ({reason})"
        super().__init__(status_code=400, error_code=1002, message=message)


class BalanceFetchDisabledException(APIException):
    """Exception raised when balance fetching is disabled for user."""

    def __init__(self, user_id: str):
        super().__init__(
            status_code=403, error_code=1003, message=f"该账户禁止查询余额: {user_id}"
        )


class DatabaseOperationException(APIException):
    """Exception raised for database operation errors."""

    def __init__(self, message: str = "数据库操作失败"):
        super().__init__(status_code=500, error_code=5001, message=message)
