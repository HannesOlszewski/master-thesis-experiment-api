from datetime import datetime

from pydantic import BaseModel, Field


class ActivityItem(BaseModel):
    id: str = Field(description="Activity item ID")
    type: str = Field(description="Activity type: login, purchase, signup, action")
    user_id: str = Field(description="User who performed the activity")
    user_name: str = Field(description="User display name")
    description: str = Field(description="Activity description")
    timestamp: datetime = Field(description="Activity timestamp")
    metadata: dict | None = Field(default=None, description="Additional metadata")


class TopItem(BaseModel):
    id: str = Field(description="Item ID")
    name: str = Field(description="Item name")
    value: float = Field(description="Item value/metric")
    change_percent: float = Field(description="Change from previous period")
    rank: int = Field(description="Current ranking")


class ActivityData(BaseModel):
    recent_activity: list[ActivityItem] = Field(description="Recent activity feed")
    top_products: list[TopItem] = Field(description="Top products by revenue")
    top_users: list[TopItem] = Field(description="Top users by activity")
    top_pages: list[TopItem] = Field(description="Top pages by visits")
