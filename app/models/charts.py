from pydantic import BaseModel, Field


class PieChartSegment(BaseModel):
    label: str = Field(description="Segment label")
    value: float = Field(description="Segment value")
    percentage: float = Field(description="Percentage of total")
    color: str | None = Field(default=None, description="Segment color (hex)")


class DatasetItem(BaseModel):
    label: str = Field(description="Dataset label")
    data: list[float] = Field(description="Dataset values")
    color: str | None = Field(default=None, description="Dataset color (hex)")


class BarChartData(BaseModel):
    labels: list[str] = Field(description="X-axis labels")
    datasets: list[DatasetItem] = Field(description="Bar chart datasets")


class LineGraphData(BaseModel):
    labels: list[str] = Field(description="X-axis labels")
    datasets: list[DatasetItem] = Field(description="Line graph datasets")


class FunnelStage(BaseModel):
    stage: str = Field(description="Funnel stage name")
    value: int = Field(description="Number of users at this stage")
    percentage: float = Field(description="Percentage of initial users")


class ChartsData(BaseModel):
    user_distribution_pie: list[PieChartSegment] = Field(
        description="User distribution by type"
    )
    revenue_by_category_pie: list[PieChartSegment] = Field(
        description="Revenue by category"
    )
    monthly_comparison_bar: BarChartData = Field(
        description="Monthly comparison bar chart"
    )
    performance_trends_line: LineGraphData = Field(
        description="Performance trends line graph"
    )
    conversion_funnel: list[FunnelStage] = Field(description="Conversion funnel data")
