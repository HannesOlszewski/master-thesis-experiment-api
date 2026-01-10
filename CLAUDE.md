# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A FastAPI-based demo dashboard API that provides read-only mock data for demonstration purposes. It generates realistic dashboard metrics, financial data, user statistics, and supports real-time updates via Server-Sent Events (SSE).

See [README.md](./README.md) for developer setup and [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) for complete API reference.

## Commands

```bash
# Install dependencies (using virtual environment)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run development server
uvicorn app.main:app --reload

# Run with Docker
docker-compose up --build

# Test endpoints
curl http://localhost:8000/health
curl -H "X-API-Key: demo-api-key-12345" http://localhost:8000/api/dashboard
```

## Architecture

### Key Files
- `app/main.py` - FastAPI app entry point, CORS config, router registration
- `app/config.py` - Settings via pydantic-settings (env vars, credentials)
- `app/auth/combined.py` - Combined auth strategy (API Key OR Bearer Token)
- `app/services/data_generator.py` - Dashboard data generation
- `app/services/event_generator.py` - SSE event generation

### Authentication Flow
```
Request → combined.py → api_key.py OR oauth2.py → AuthInfo | 401
```

Protected endpoints use `Depends(authenticate)` from `app/auth/combined.py`.

Demo credentials in `app/config.py`:
- API Keys: `demo-api-key-12345`, `test-key-67890`
- Bearer Tokens: `demo-bearer-token-abc123`, `test-bearer-token-xyz789`

### API Endpoints
| Endpoint | Auth | Description |
|----------|------|-------------|
| `GET /` | No | API info |
| `GET /health` | No | Health check |
| `GET /api/dashboard` | Yes | Full dashboard data (`DashboardResponse`) |
| `GET /api/events` | Yes | SSE stream (5 event types, 1-5s intervals) |

### Model Structure
`DashboardResponse` in `app/models/dashboard.py` aggregates:
- `UserStatistics` (user_stats.py)
- `FinancialData` (financial.py)
- `TimeSeriesData` (time_series.py)
- `SystemHealthMetrics` (system_health.py)
- `GeographicData` (geographic.py)
- `ActivityData` (activity.py)
- `ChartsData` (charts.py)

SSE events defined in `app/models/events.py`: `NewTransactionEvent`, `MetricChangeEvent`, `AlertEvent`, `UserActivityEvent`, `SystemStatusEvent`

### Adding New Features
- New endpoints: Add router in `app/routers/`, register in `app/main.py`
- New data sections: Add model in `app/models/`, add generator method in `data_generator.py`, include in `DashboardResponse`
- New SSE events: Add event model in `events.py`, add generator in `event_generator.py`
