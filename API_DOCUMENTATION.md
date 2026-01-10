# API Documentation

Complete reference documentation for the Demo Dashboard API.

## Table of Contents

- [Introduction](#introduction)
- [Base URL](#base-url)
- [Interactive Documentation](#interactive-documentation)
- [Authentication](#authentication)
- [Endpoints](#endpoints)
- [Response Models](#response-models)
- [SSE Event Types](#sse-event-types)
- [Error Responses](#error-responses)
- [Code Examples](#code-examples)

---

## Introduction

The Demo Dashboard API is a read-only REST API that provides comprehensive mock dashboard data for demonstration and testing purposes. It offers:

- A single endpoint for fetching all dashboard metrics
- Real-time updates via Server-Sent Events (SSE)
- Realistic randomized data for user statistics, financial metrics, system health, and more

---

## Base URL

```
http://localhost:8000
```

All API endpoints are relative to this base URL.

---

## Interactive Documentation

The API provides built-in interactive documentation:

| Documentation | URL | Description |
|--------------|-----|-------------|
| **Swagger UI** | `/docs` | Interactive API explorer with "Try it out" functionality |
| **ReDoc** | `/redoc` | Clean, readable API documentation |
| **OpenAPI Spec** | `/openapi.json` | Raw OpenAPI 3.0 specification (JSON) |

These endpoints do not require authentication.

---

## Authentication

All protected endpoints require authentication via one of two methods:

### API Key Authentication

Include the `X-API-Key` header with a valid API key.

```
X-API-Key: demo-api-key-12345
```

**Valid API Keys:**
- `demo-api-key-12345`
- `test-key-67890`

### OAuth2 Bearer Token

Include the `Authorization` header with a Bearer token.

```
Authorization: Bearer demo-bearer-token-abc123
```

**Valid Bearer Tokens:**
- `demo-bearer-token-abc123`
- `test-bearer-token-xyz789`

### Protected Endpoints
- `GET /api/dashboard`
- `GET /api/events`

### Public Endpoints (No Authentication Required)
- `GET /`
- `GET /health`
- `GET /docs`
- `GET /redoc`
- `GET /openapi.json`

---

## Endpoints

### GET /

Returns basic API information.

**Authentication:** None

**Response:**
```json
{
  "name": "Demo Dashboard API",
  "version": "1.0.0",
  "docs": "/docs",
  "openapi": "/openapi.json"
}
```

---

### GET /health

Health check endpoint.

**Authentication:** None

**Response:**
```json
{
  "status": "healthy"
}
```

---

### GET /api/dashboard

Returns comprehensive dashboard data in a single request.

**Authentication:** Required (API Key or Bearer Token)

**Response:** `DashboardResponse` object (see [Response Models](#response-models))

**Status Codes:**
| Code | Description |
|------|-------------|
| 200 | Dashboard data retrieved successfully |
| 401 | Authentication required or invalid credentials |

---

### GET /api/events

Server-Sent Events stream for real-time dashboard updates.

**Authentication:** Required (API Key or Bearer Token)

**Content-Type:** `text/event-stream`

**Event Format:**
```
event: <event_type>
data: <JSON payload>

```

Events are generated at random intervals between 1-5 seconds. See [SSE Event Types](#sse-event-types) for details.

**Status Codes:**
| Code | Description |
|------|-------------|
| 200 | SSE stream established |
| 401 | Authentication required or invalid credentials |

---

## Response Models

### DashboardResponse

The main response object returned by `/api/dashboard`.

```json
{
  "metadata": { ... },
  "user_statistics": { ... },
  "financial": { ... },
  "time_series": { ... },
  "system_health": { ... },
  "geographic": { ... },
  "activity": { ... },
  "charts": { ... }
}
```

---

### Metadata

```json
{
  "generated_at": "2024-01-15T10:30:00.000Z",
  "data_freshness": "real-time",
  "api_version": "1.0.0"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `generated_at` | datetime | Timestamp when data was generated |
| `data_freshness` | string | Data freshness indicator: `real-time`, `cached`, `static` |
| `api_version` | string | API version |

---

### UserStatistics

```json
{
  "total_users": 75000,
  "active_users": 28000,
  "new_users_today": 250,
  "new_users_this_week": 1800,
  "new_users_this_month": 8500,
  "growth": {
    "daily_growth_percent": 2.5,
    "weekly_growth_percent": 5.8,
    "monthly_growth_percent": 12.3
  },
  "average_session_duration_minutes": 15.5,
  "retention_rate_percent": 72.3
}
```

| Field | Type | Description |
|-------|------|-------------|
| `total_users` | integer | Total registered users |
| `active_users` | integer | Currently active users |
| `new_users_today` | integer | New users registered today |
| `new_users_this_week` | integer | New users registered this week |
| `new_users_this_month` | integer | New users registered this month |
| `growth` | UserGrowthMetrics | User growth metrics |
| `average_session_duration_minutes` | float | Average session duration in minutes |
| `retention_rate_percent` | float | User retention rate percentage |

#### UserGrowthMetrics

| Field | Type | Description |
|-------|------|-------------|
| `daily_growth_percent` | float | Daily user growth percentage |
| `weekly_growth_percent` | float | Weekly user growth percentage |
| `monthly_growth_percent` | float | Monthly user growth percentage |

---

### FinancialData

```json
{
  "revenue": {
    "total_revenue": 1250000.00,
    "revenue_today": 12500.50,
    "revenue_this_week": 85000.00,
    "revenue_this_month": 320000.00,
    "average_transaction_value": 85.50,
    "total_transactions": 14620,
    "currency": "USD"
  },
  "recent_transactions": [...],
  "pending_amount": 5200.00,
  "refund_rate_percent": 2.3
}
```

| Field | Type | Description |
|-------|------|-------------|
| `revenue` | RevenueMetrics | Revenue metrics |
| `recent_transactions` | Transaction[] | List of recent transactions |
| `pending_amount` | float | Total pending transaction amount |
| `refund_rate_percent` | float | Refund rate percentage |

#### RevenueMetrics

| Field | Type | Description |
|-------|------|-------------|
| `total_revenue` | float | Total revenue all-time |
| `revenue_today` | float | Revenue generated today |
| `revenue_this_week` | float | Revenue generated this week |
| `revenue_this_month` | float | Revenue generated this month |
| `average_transaction_value` | float | Average transaction value |
| `total_transactions` | integer | Total number of transactions |
| `currency` | string | Primary currency |

#### Transaction

```json
{
  "id": "TXN-A1B2C3D4",
  "amount": 125.50,
  "currency": "USD",
  "type": "purchase",
  "timestamp": "2024-01-15T10:25:00.000Z",
  "user_id": "USR-1234",
  "status": "completed"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique transaction identifier |
| `amount` | float | Transaction amount |
| `currency` | string | Currency code (e.g., USD) |
| `type` | string | Transaction type: `purchase`, `refund`, `subscription` |
| `timestamp` | datetime | Transaction timestamp |
| `user_id` | string | User who made the transaction |
| `status` | string | Status: `completed`, `pending`, `failed` |

---

### TimeSeriesData

```json
{
  "daily_active_users": [
    { "timestamp": "2024-01-01", "value": 25000 },
    { "timestamp": "2024-01-02", "value": 26500 }
  ],
  "daily_revenue": [...],
  "weekly_signups": [...],
  "monthly_revenue": [...],
  "hourly_requests": [...]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `daily_active_users` | DataPoint[] | Daily active users (last 30 days) |
| `daily_revenue` | DataPoint[] | Daily revenue (last 30 days) |
| `weekly_signups` | DataPoint[] | Weekly signups (last 12 weeks) |
| `monthly_revenue` | DataPoint[] | Monthly revenue (last 12 months) |
| `hourly_requests` | DataPoint[] | Hourly API requests (last 24 hours) |

#### DataPoint

| Field | Type | Description |
|-------|------|-------------|
| `timestamp` | date or datetime | Data point date/time |
| `value` | float | Data point value |

---

### SystemHealthMetrics

```json
{
  "overall_status": "healthy",
  "uptime_percent": 99.95,
  "average_latency_ms": 45.2,
  "p99_latency_ms": 250.5,
  "error_rate_percent": 0.15,
  "requests_per_second": 850.5,
  "active_connections": 2500,
  "cpu_usage_percent": 35.5,
  "memory_usage_percent": 62.3,
  "disk_usage_percent": 45.0,
  "services": [...]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `overall_status` | string | Overall system status: `healthy`, `degraded`, `critical` |
| `uptime_percent` | float | Overall system uptime percentage |
| `average_latency_ms` | float | Average response latency in milliseconds |
| `p99_latency_ms` | float | 99th percentile latency in milliseconds |
| `error_rate_percent` | float | Error rate percentage |
| `requests_per_second` | float | Current requests per second |
| `active_connections` | integer | Number of active connections |
| `cpu_usage_percent` | float | CPU usage percentage |
| `memory_usage_percent` | float | Memory usage percentage |
| `disk_usage_percent` | float | Disk usage percentage |
| `services` | ServiceStatus[] | Individual service statuses |

#### ServiceStatus

```json
{
  "name": "API Gateway",
  "status": "healthy",
  "uptime_percent": 99.99,
  "last_check": "2024-01-15T10:29:30.000Z"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Service name |
| `status` | string | Status: `healthy`, `degraded`, `down` |
| `uptime_percent` | float | Service uptime percentage |
| `last_check` | datetime | Last health check timestamp |

---

### GeographicData

```json
{
  "top_countries": [...],
  "top_regions": [...],
  "users_by_continent": {
    "North America": 25000,
    "Europe": 18000,
    "Asia": 15000,
    "South America": 8000,
    "Oceania": 5000,
    "Africa": 4000
  }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `top_countries` | RegionData[] | Top countries by user count |
| `top_regions` | RegionData[] | Top regions by user count |
| `users_by_continent` | object | User count by continent (key-value pairs) |

#### RegionData

```json
{
  "region": "United States",
  "country_code": "US",
  "users": 25000,
  "revenue": 625000.00,
  "percentage_of_total": 33.3
}
```

| Field | Type | Description |
|-------|------|-------------|
| `region` | string | Region or country name |
| `country_code` | string | ISO country code |
| `users` | integer | Number of users in this region |
| `revenue` | float | Revenue from this region |
| `percentage_of_total` | float | Percentage of total users/revenue |

---

### ActivityData

```json
{
  "recent_activity": [...],
  "top_products": [...],
  "top_users": [...],
  "top_pages": [...]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `recent_activity` | ActivityItem[] | Recent activity feed |
| `top_products` | TopItem[] | Top products by revenue |
| `top_users` | TopItem[] | Top users by activity |
| `top_pages` | TopItem[] | Top pages by visits |

#### ActivityItem

```json
{
  "id": "ACT-a1b2c3d4",
  "type": "purchase",
  "user_id": "USR-1234",
  "user_name": "Alice Smith",
  "description": "Alice Smith purchased Pro Subscription",
  "timestamp": "2024-01-15T10:28:00.000Z",
  "metadata": null
}
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Activity item ID |
| `type` | string | Activity type: `login`, `purchase`, `signup`, `action` |
| `user_id` | string | User who performed the activity |
| `user_name` | string | User display name |
| `description` | string | Activity description |
| `timestamp` | datetime | Activity timestamp |
| `metadata` | object or null | Additional metadata (optional) |

#### TopItem

```json
{
  "id": "PROD-1",
  "name": "Pro Subscription",
  "value": 85000.00,
  "change_percent": 15.5,
  "rank": 1
}
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Item ID |
| `name` | string | Item name |
| `value` | float | Item value/metric |
| `change_percent` | float | Change from previous period |
| `rank` | integer | Current ranking |

---

### ChartsData

```json
{
  "user_distribution_pie": [...],
  "revenue_by_category_pie": [...],
  "monthly_comparison_bar": {...},
  "performance_trends_line": {...},
  "conversion_funnel": [...]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `user_distribution_pie` | PieChartSegment[] | User distribution by type |
| `revenue_by_category_pie` | PieChartSegment[] | Revenue by category |
| `monthly_comparison_bar` | BarChartData | Monthly comparison bar chart |
| `performance_trends_line` | LineGraphData | Performance trends line graph |
| `conversion_funnel` | FunnelStage[] | Conversion funnel data |

#### PieChartSegment

```json
{
  "label": "Pro",
  "value": 15000,
  "percentage": 25.5,
  "color": "#3B82F6"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `label` | string | Segment label |
| `value` | float | Segment value |
| `percentage` | float | Percentage of total |
| `color` | string or null | Segment color (hex) |

#### BarChartData / LineGraphData

```json
{
  "labels": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  "datasets": [
    {
      "label": "Revenue",
      "data": [150000, 180000, 165000, 200000, 220000, 250000],
      "color": "#3B82F6"
    }
  ]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `labels` | string[] | X-axis labels |
| `datasets` | DatasetItem[] | Chart datasets |

#### DatasetItem

| Field | Type | Description |
|-------|------|-------------|
| `label` | string | Dataset label |
| `data` | float[] | Dataset values |
| `color` | string or null | Dataset color (hex) |

#### FunnelStage

```json
{
  "stage": "Visitors",
  "value": 150000,
  "percentage": 100.0
}
```

| Field | Type | Description |
|-------|------|-------------|
| `stage` | string | Funnel stage name |
| `value` | integer | Number of users at this stage |
| `percentage` | float | Percentage of initial users |

---

## SSE Event Types

The `/api/events` endpoint streams the following event types:

### new_transaction

New financial transaction notification.

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2024-01-15T10:30:00.000Z",
  "event_type": "new_transaction",
  "transaction_id": "TXN-A1B2C3D4",
  "amount": 125.50,
  "currency": "USD",
  "user_id": "USR-1234"
}
```

### metric_change

Dashboard metric value update.

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440001",
  "timestamp": "2024-01-15T10:30:05.000Z",
  "event_type": "metric_change",
  "metric_name": "active_users",
  "old_value": 500.0,
  "new_value": 525.0,
  "change_percent": 5.0
}
```

### alert

System alert with severity level.

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440002",
  "timestamp": "2024-01-15T10:30:10.000Z",
  "event_type": "alert",
  "severity": "warning",
  "title": "High Traffic",
  "message": "Unusually high traffic detected",
  "source": "API Gateway"
}
```

**Severity levels:** `info`, `warning`, `error`, `critical`

### user_activity

User action notification.

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440003",
  "timestamp": "2024-01-15T10:30:15.000Z",
  "event_type": "user_activity",
  "activity_type": "purchase",
  "user_id": "USR-5678",
  "user_name": "Bob Johnson",
  "description": "Bob Johnson purchased Enterprise Plan"
}
```

### system_status

Service health status update.

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440004",
  "timestamp": "2024-01-15T10:30:20.000Z",
  "event_type": "system_status",
  "service_name": "Database",
  "status": "healthy",
  "message": "Database is operating normally"
}
```

**Status values:** `healthy`, `degraded`, `recovered`

---

## Error Responses

### 401 Unauthorized

Returned when authentication is missing or invalid.

```json
{
  "detail": "Invalid or missing authentication credentials. Provide either X-API-Key header or Authorization: Bearer <token>"
}
```

**Headers included:**
```
WWW-Authenticate: Bearer, ApiKey realm="dashboard"
```

---

## Code Examples

### Fetch Dashboard Data

#### curl

```bash
# Using API Key
curl -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8000/api/dashboard

# Using Bearer Token
curl -H "Authorization: Bearer demo-bearer-token-abc123" \
  http://localhost:8000/api/dashboard
```

**Expected Response:**
```json
{
  "metadata": {
    "generated_at": "2024-01-15T10:30:00.000000",
    "data_freshness": "real-time",
    "api_version": "1.0.0"
  },
  "user_statistics": {
    "total_users": 75234,
    "active_users": 28500,
    "new_users_today": 312,
    ...
  },
  "financial": { ... },
  "time_series": { ... },
  "system_health": { ... },
  "geographic": { ... },
  "activity": { ... },
  "charts": { ... }
}
```

#### JavaScript (fetch)

```javascript
// Using API Key
const response = await fetch('http://localhost:8000/api/dashboard', {
  headers: {
    'X-API-Key': 'demo-api-key-12345'
  }
});
const data = await response.json();
console.log(data.user_statistics.total_users);

// Using Bearer Token
const response = await fetch('http://localhost:8000/api/dashboard', {
  headers: {
    'Authorization': 'Bearer demo-bearer-token-abc123'
  }
});
const data = await response.json();
```

---

### Subscribe to SSE Events

#### curl

```bash
curl -N -H "X-API-Key: demo-api-key-12345" \
  http://localhost:8000/api/events
```

**Expected Output (streaming):**
```
event: new_transaction
data: {"event_id":"abc123","timestamp":"2024-01-15T10:30:00.000000","event_type":"new_transaction","transaction_id":"TXN-A1B2C3D4","amount":125.5,"currency":"USD","user_id":"USR-1234"}

event: metric_change
data: {"event_id":"def456","timestamp":"2024-01-15T10:30:03.000000","event_type":"metric_change","metric_name":"active_users","old_value":500.0,"new_value":512.0,"change_percent":2.4}

event: alert
data: {"event_id":"ghi789","timestamp":"2024-01-15T10:30:08.000000","event_type":"alert","severity":"info","title":"New Feature","message":"New dashboard features are now available","source":"Auth Service"}
```

#### JavaScript (EventSource)

```javascript
const eventSource = new EventSource(
  'http://localhost:8000/api/events',
  {
    headers: {
      'X-API-Key': 'demo-api-key-12345'
    }
  }
);

// Note: Standard EventSource doesn't support custom headers.
// Use fetch with ReadableStream or a polyfill like event-source-polyfill

// Using fetch for SSE with authentication:
async function subscribeToEvents() {
  const response = await fetch('http://localhost:8000/api/events', {
    headers: {
      'X-API-Key': 'demo-api-key-12345'
    }
  });

  const reader = response.body.getReader();
  const decoder = new TextDecoder();

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;

    const text = decoder.decode(value);
    const lines = text.split('\n');

    let eventType = '';
    for (const line of lines) {
      if (line.startsWith('event:')) {
        eventType = line.slice(7).trim();
      } else if (line.startsWith('data:')) {
        const data = JSON.parse(line.slice(5).trim());
        handleEvent(eventType, data);
      }
    }
  }
}

function handleEvent(eventType, data) {
  switch (eventType) {
    case 'new_transaction':
      console.log(`New transaction: $${data.amount} ${data.currency}`);
      break;
    case 'metric_change':
      console.log(`${data.metric_name}: ${data.old_value} → ${data.new_value}`);
      break;
    case 'alert':
      console.log(`[${data.severity.toUpperCase()}] ${data.title}: ${data.message}`);
      break;
    case 'user_activity':
      console.log(`Activity: ${data.description}`);
      break;
    case 'system_status':
      console.log(`${data.service_name} is ${data.status}`);
      break;
  }
}

subscribeToEvents();
```

---

### Health Check

#### curl

```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy"
}
```

#### JavaScript

```javascript
const response = await fetch('http://localhost:8000/health');
const health = await response.json();
console.log(health.status); // "healthy"
```

---

## Usage Notes

- This is a **demo API** with mock data - values are randomly generated on each request
- SSE events stream continuously at 1-5 second intervals until the connection is closed
- All timestamps are in UTC (ISO 8601 format)
- The API allows all CORS origins for demo purposes
- Rate limiting is not enforced on this demo API
