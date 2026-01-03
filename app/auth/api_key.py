from fastapi import Security
from fastapi.security import APIKeyHeader

from app.config import settings

api_key_header = APIKeyHeader(
    name=settings.api_key_header_name,
    auto_error=False,
    description="API key for authentication",
)


async def verify_api_key(
    api_key: str | None = Security(api_key_header),
) -> str | None:
    """Verify API key and return it if valid, None otherwise."""
    if api_key and api_key in settings.valid_api_keys:
        return api_key
    return None
