from fastapi import APIRouter, Depends

from app.auth.combined import AuthInfo, authenticate
from app.models.dashboard import DashboardResponse
from app.services.data_generator import DashboardDataGenerator

router = APIRouter(prefix="/api", tags=["Dashboard"])
data_generator = DashboardDataGenerator()


@router.get(
    "/dashboard",
    response_model=DashboardResponse,
    summary="Get Dashboard Data",
    description="Returns comprehensive dashboard data including user statistics, "
    "financial metrics, time series data, system health, geographic distribution, "
    "activity feeds, and chart data.",
    responses={
        200: {"description": "Dashboard data retrieved successfully"},
        401: {"description": "Authentication required"},
    },
)
async def get_dashboard(
    auth: AuthInfo = Depends(authenticate),
) -> DashboardResponse:
    """
    Retrieve all dashboard data in a single response.

    Requires authentication via:
    - API Key: Include `X-API-Key` header
    - OAuth2: Include `Authorization: Bearer <token>` header

    Returns comprehensive dashboard data with:
    - User statistics (total users, growth, retention)
    - Financial data (revenue, transactions)
    - Time series (daily/weekly/monthly trends)
    - System health (uptime, latency, services)
    - Geographic data (users by region/country)
    - Activity (recent events, top items)
    - Charts (pie, bar, line, funnel)
    """
    return data_generator.generate_dashboard()
