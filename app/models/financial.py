from datetime import datetime

from pydantic import BaseModel, Field


class Transaction(BaseModel):
    id: str = Field(description="Unique transaction identifier")
    amount: float = Field(description="Transaction amount")
    currency: str = Field(description="Currency code (e.g., USD)")
    type: str = Field(description="Transaction type: purchase, refund, subscription")
    timestamp: datetime = Field(description="Transaction timestamp")
    user_id: str = Field(description="User who made the transaction")
    status: str = Field(description="Status: completed, pending, failed")


class RevenueMetrics(BaseModel):
    total_revenue: float = Field(description="Total revenue all-time")
    revenue_today: float = Field(description="Revenue generated today")
    revenue_this_week: float = Field(description="Revenue generated this week")
    revenue_this_month: float = Field(description="Revenue generated this month")
    average_transaction_value: float = Field(description="Average transaction value")
    total_transactions: int = Field(description="Total number of transactions")
    currency: str = Field(description="Primary currency")


class FinancialData(BaseModel):
    revenue: RevenueMetrics = Field(description="Revenue metrics")
    recent_transactions: list[Transaction] = Field(
        description="List of recent transactions"
    )
    pending_amount: float = Field(description="Total pending transaction amount")
    refund_rate_percent: float = Field(description="Refund rate percentage")
