from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Demo Dashboard API"
    api_version: str = "1.0.0"
    debug: bool = False

    # API Key Authentication
    valid_api_keys: list[str] = ["demo-api-key-12345", "test-key-67890"]
    api_key_header_name: str = "X-API-Key"

    # OAuth2 Configuration - demo tokens for testing
    valid_bearer_tokens: list[str] = [
        "demo-bearer-token-abc123",
        "test-bearer-token-xyz789",
    ]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
