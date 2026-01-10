# Demo Dashboard API

A FastAPI-based read-only demo API that provides realistic mock dashboard data for demonstration and testing purposes. Perfect for frontend development, API integration testing, or learning purposes.

## Features

- **Dashboard Data Endpoint** - Comprehensive dashboard metrics in a single request
- **Real-time Updates** - Server-Sent Events (SSE) for live data streaming
- **Dual Authentication** - Supports both API Key and OAuth2 Bearer Token
- **Interactive Docs** - Built-in Swagger UI and ReDoc documentation
- **Docker Support** - Ready to deploy with Docker Compose

## Quick Start

```bash
# Clone and setup
git clone <repository-url>
cd master-thesis-experiment-api
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload

# Test it
curl http://localhost:8000/health
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/dashboard
```

## Installation

### Prerequisites
- Python 3.12+
- pip

### Local Development

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Copy environment file:
   ```bash
   cp .env.example .env
   ```

### Running the Server

**Development mode (with auto-reload):**
```bash
uvicorn app.main:app --reload
```

**Production mode:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**With Docker:**
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`.

## API Documentation

Once running, access the interactive documentation at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

For detailed API reference, see [API_DOCUMENTATION.md](./API_DOCUMENTATION.md).

## Project Structure

```
app/
├── main.py              # FastAPI application entry point
├── config.py            # Settings and configuration
├── auth/                # Authentication modules
│   ├── api_key.py       # API Key authentication
│   ├── oauth2.py        # OAuth2 Bearer Token authentication
│   └── combined.py      # Combined auth strategy
├── models/              # Pydantic data models
│   ├── dashboard.py     # Main dashboard response model
│   ├── user_stats.py    # User statistics models
│   ├── financial.py     # Financial/transaction models
│   ├── time_series.py   # Time series data points
│   ├── system_health.py # System health metrics
│   ├── geographic.py    # Geographic distribution data
│   ├── activity.py      # Activity feed and top items
│   ├── charts.py        # Chart data (pie, bar, line, funnel)
│   └── events.py        # SSE event models
├── routers/             # API route handlers
│   ├── dashboard.py     # /api/dashboard endpoint
│   └── events.py        # /api/events SSE endpoint
└── services/            # Business logic
    ├── data_generator.py   # Dashboard data generation
    └── event_generator.py  # SSE event generation
```

## Configuration

Configuration is managed via environment variables or `.env` file:

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | `Demo Dashboard API` | Application name |
| `API_VERSION` | `1.0.0` | API version |
| `DEBUG` | `false` | Debug mode |
| `VALID_API_KEYS` | `["demo-api-key-12345", "test-key-67890"]` | Valid API keys (JSON array) |
| `API_KEY_HEADER_NAME` | `X-API-Key` | API key header name |
| `VALID_BEARER_TOKENS` | `["demo-bearer-token-abc123", "test-bearer-token-xyz789"]` | Valid bearer tokens (JSON array) |

## Authentication

All protected endpoints (`/api/dashboard`, `/api/events`) require authentication via one of:

### API Key
Add the `X-API-Key` header:
```bash
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/dashboard
```

### OAuth2 Bearer Token
Add the `Authorization` header:
```bash
curl -H "Authorization: Bearer demo-bearer-token-abc123" http://localhost:8000/api/dashboard
```

### Demo Credentials
- **API Keys**: `demo-api-key-12345`, `test-key-67890`
- **Bearer Tokens**: `demo-bearer-token-abc123`, `test-bearer-token-xyz789`

## Architecture

### Data Flow

```
Request → Authentication → Router → Service → Response
                ↓
         API Key OR OAuth2
         (combined.py)
```

### Key Components

1. **Authentication Layer** (`app/auth/`)
   - `api_key.py`: Validates X-API-Key header
   - `oauth2.py`: Validates Bearer tokens
   - `combined.py`: Accepts either method, returns `AuthInfo` or 401

2. **Data Generators** (`app/services/`)
   - `DashboardDataGenerator`: Creates randomized but realistic dashboard snapshots
   - `EventGenerator`: Produces SSE events at 1-5 second intervals

3. **Models** (`app/models/`)
   - `DashboardResponse`: Aggregates all domain models into single response
   - Domain models: UserStatistics, FinancialData, TimeSeriesData, etc.
   - Event models: 5 SSE event types for real-time updates

### SSE Event Types
- `new_transaction` - New financial transactions
- `metric_change` - Dashboard metric value changes
- `alert` - System alerts (info/warning/error/critical)
- `user_activity` - User actions
- `system_status` - Service health updates

## Dependencies

- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation and settings
- **sse-starlette** - Server-Sent Events support
- **python-dotenv** - Environment variable loading

## License

This project is for demonstration purposes.
