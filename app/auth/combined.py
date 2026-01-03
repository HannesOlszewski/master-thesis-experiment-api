from fastapi import Depends, HTTPException, status

from .api_key import verify_api_key
from .oauth2 import verify_bearer_token


class AuthInfo:
    """Authentication information."""

    def __init__(self, auth_type: str, credential: str):
        self.auth_type = auth_type
        self.credential = credential


async def authenticate(
    api_key: str | None = Depends(verify_api_key),
    bearer_token: str | None = Depends(verify_bearer_token),
) -> AuthInfo:
    """
    Combined authentication - accepts either API Key or Bearer Token.
    Returns AuthInfo on success, raises 401 on failure.
    """
    if api_key:
        return AuthInfo(auth_type="api_key", credential=api_key)
    if bearer_token:
        return AuthInfo(auth_type="bearer_token", credential=bearer_token)

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing authentication credentials. "
        "Provide either X-API-Key header or Authorization: Bearer <token>",
        headers={"WWW-Authenticate": 'Bearer, ApiKey realm="dashboard"'},
    )
