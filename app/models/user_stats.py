from pydantic import BaseModel, Field


class UserGrowthMetrics(BaseModel):
    daily_growth_percent: float = Field(description="Daily user growth percentage")
    weekly_growth_percent: float = Field(description="Weekly user growth percentage")
    monthly_growth_percent: float = Field(description="Monthly user growth percentage")


class UserStatistics(BaseModel):
    total_users: int = Field(description="Total registered users")
    active_users: int = Field(description="Currently active users")
    new_users_today: int = Field(description="New users registered today")
    new_users_this_week: int = Field(description="New users registered this week")
    new_users_this_month: int = Field(description="New users registered this month")
    growth: UserGrowthMetrics = Field(description="User growth metrics")
    average_session_duration_minutes: float = Field(
        description="Average session duration in minutes"
    )
    retention_rate_percent: float = Field(description="User retention rate percentage")
