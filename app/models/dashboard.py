from datetime import datetime

from pydantic import BaseModel, Field

from .activity import ActivityData
from .charts import ChartsData
from .financial import FinancialData
from .geographic import GeographicData
from .system_health import SystemHealthMetrics
from .time_series import TimeSeriesData
from .user_stats import UserStatistics


class DashboardMetadata(BaseModel):
    generated_at: datetime = Field(description="Timestamp when data was generated")
    data_freshness: str = Field(
        description="Data freshness indicator: real-time, cached, static"
    )
    api_version: str = Field(description="API version")


class DashboardResponse(BaseModel):
    metadata: DashboardMetadata = Field(description="Response metadata")
    user_statistics: UserStatistics = Field(description="User statistics")
    financial: FinancialData = Field(description="Financial data")
    time_series: TimeSeriesData = Field(description="Time series data")
    system_health: SystemHealthMetrics = Field(description="System health metrics")
    geographic: GeographicData = Field(description="Geographic data")
    activity: ActivityData = Field(description="Activity data")
    charts: ChartsData = Field(description="Chart data")
