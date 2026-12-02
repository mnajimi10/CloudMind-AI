
import logging
from core.config import get_settings
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from core.logging_config import setup_logging
from api.routers import health, costs
from api.routers import chat
from fastapi.middleware.cors import CORSMiddleware

setup_logging()

logger = logging.getLogger(__name__)

settings = get_settings()
app = FastAPI(
    title=settings.APP_NAME,
    description="FinOps analytics API for Azure cloud costs.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:4173",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception,
):
    logger.exception(
        "Unhandled exception on %s %s",
        request.method,
        request.url.path,
    )

    return JSONResponse(
        status_code=500,
        content={
            "error": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected error occurred.",
        },
    )


app.include_router(health.router)
app.include_router(costs.router)
app.include_router(chat.router)


@app.get("/", tags=["Root"])
def root():
    return {
        "application": "CloudMind AI",
        "message": "Welcome to CloudMind AI API",
        "documentation": "/docs",
    }
