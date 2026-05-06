"""FastAPI application entry point."""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import settings
from app.api.v1.endpoints import balance
from app.exceptions import APIException


def create_application() -> FastAPI:
    """Create and configure FastAPI application."""

    app = FastAPI(
        title="UserAssetsAPI",
        description="User asset management API with balance query functionality",
        version="1.0.0",
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(balance.router, prefix=f"/api/{settings.API_VERSION}")

    # Register exception handlers
    @app.exception_handler(APIException)
    async def api_exception_handler(request: Request, exc: APIException):
        """Handle custom API exceptions."""
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "result": None,
                "isSuccess": False,
                "errorCode": exc.error_code,
                "operationId": "",
                "message": exc.message,
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Handle unexpected exceptions."""
        return JSONResponse(
            status_code=500,
            content={
                "result": None,
                "isSuccess": False,
                "errorCode": 5000,
                "operationId": "",
                "message": f"Internal server error: {str(exc)}",
            },
        )

    # Health check endpoint
    @app.get("/health")
    def health_check():
        """Health check endpoint."""
        return {
            "status": "healthy",
            "version": app.version,
            "environment": settings.ENVIRONMENT,
        }

    return app


app = create_application()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
