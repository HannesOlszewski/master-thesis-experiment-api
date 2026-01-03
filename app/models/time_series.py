from datetime import date, datetime
from typing import Annotated, Union

from pydantic import BaseModel, Field


class DataPoint(BaseModel):
    timestamp: Annotated[
        Union[date, datetime], Field(description="Data point date/time")
    ]
    value: Annotated[float, Field(description="Data point value")]


class TimeSeriesData(BaseModel):
    daily_active_users: list[DataPoint] = Field(
        description="Daily active users for the last 30 days"
    )
    daily_revenue: list[DataPoint] = Field(
        description="Daily revenue for the last 30 days"
    )
    weekly_signups: list[DataPoint] = Field(
        description="Weekly signups for the last 12 weeks"
    )
    monthly_revenue: list[DataPoint] = Field(
        description="Monthly revenue for the last 12 months"
    )
    hourly_requests: list[DataPoint] = Field(
        description="Hourly API requests for the last 24 hours"
    )
