from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import dashboard, events

app = FastAPI(
    title=settings.app_name,
    version=settings.api_version,
    description="""
## Demo Dashboard API

A read-only demo API that provides comprehensive dashboard data for demonstration purposes.

### Features
- **Dashboard Endpoint**: Get all dashboard data in a single request
- **Live Updates**: Real-time updates via Server-Sent Events
- **Authentication**: Supports both API Key and OAuth2 Bearer Token

### Authentication
All endpoints require authentication. Use one of:
- **API Key**: Add `X-API-Key: <your-key>` header
- **OAuth2**: Add `Authorization: Bearer <your-token>` header

### Demo Credentials
- API Keys: `demo-api-key-12345`, `test-key-67890`
- Bearer Tokens: `demo-bearer-token-abc123`, `test-bearer-token-xyz789`
""",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# CORS middleware - allow all origins for demo purposes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(dashboard.router)
app.include_router(events.router)


@app.get("/", tags=["Health"], summary="API Root")
async def root() -> dict:
    """
    API root endpoint. Returns basic API information.
    """
    return {
        "name": settings.app_name,
        "version": settings.api_version,
        "docs": "/docs",
        "openapi": "/openapi.json",
    }


@app.get("/health", tags=["Health"], summary="Health Check")
async def health_check() -> dict:
    """
    Health check endpoint. Returns current API status.
    """
    return {"status": "healthy"}
