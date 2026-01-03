from pydantic import BaseModel, Field


class RegionData(BaseModel):
    region: str = Field(description="Region or country name")
    country_code: str = Field(description="ISO country code")
    users: int = Field(description="Number of users in this region")
    revenue: float = Field(description="Revenue from this region")
    percentage_of_total: float = Field(description="Percentage of total users/revenue")


class GeographicData(BaseModel):
    top_countries: list[RegionData] = Field(description="Top countries by user count")
    top_regions: list[RegionData] = Field(description="Top regions by user count")
    users_by_continent: dict[str, int] = Field(
        description="User count by continent"
    )
