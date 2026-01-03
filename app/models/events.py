from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class BaseEvent(BaseModel):
    event_id: str = Field(description="Unique event identifier")
    timestamp: datetime = Field(description="Event timestamp")


class NewTransactionEvent(BaseEvent):
    event_type: Literal["new_transaction"] = "new_transaction"
    transaction_id: str = Field(description="Transaction ID")
    amount: float = Field(description="Transaction amount")
    currency: str = Field(description="Currency code")
    user_id: str = Field(description="User ID")


class MetricChangeEvent(BaseEvent):
    event_type: Literal["metric_change"] = "metric_change"
    metric_name: str = Field(description="Name of the changed metric")
    old_value: float = Field(description="Previous value")
    new_value: float = Field(description="New value")
    change_percent: float = Field(description="Percentage change")


class AlertEvent(BaseEvent):
    event_type: Literal["alert"] = "alert"
    severity: str = Field(description="Alert severity: info, warning, error, critical")
    title: str = Field(description="Alert title")
    message: str = Field(description="Alert message")
    source: str = Field(description="Alert source")


class UserActivityEvent(BaseEvent):
    event_type: Literal["user_activity"] = "user_activity"
    activity_type: str = Field(description="Type of activity")
    user_id: str = Field(description="User ID")
    user_name: str = Field(description="User display name")
    description: str = Field(description="Activity description")


class SystemStatusEvent(BaseEvent):
    event_type: Literal["system_status"] = "system_status"
    service_name: str = Field(description="Service name")
    status: str = Field(description="Service status")
    message: str = Field(description="Status message")
