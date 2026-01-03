from fastapi import Security
from fastapi.security import OAuth2PasswordBearer

from app.config import settings

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="token",
    auto_error=False,
    description="OAuth2 Bearer token for authentication",
)


async def verify_bearer_token(
    token: str | None = Security(oauth2_scheme),
) -> str | None:
    """Verify Bearer token and return it if valid, None otherwise."""
    if token and token in settings.valid_bearer_tokens:
        return token
    return None
