from datetime import datetime

from pydantic import BaseModel, Field


class ServiceStatus(BaseModel):
    name: str = Field(description="Service name")
    status: str = Field(description="Status: healthy, degraded, down")
    uptime_percent: float = Field(description="Service uptime percentage")
    last_check: datetime = Field(description="Last health check timestamp")


class SystemHealthMetrics(BaseModel):
    overall_status: str = Field(description="Overall system status: healthy, degraded, critical")
    uptime_percent: float = Field(description="Overall system uptime percentage")
    average_latency_ms: float = Field(description="Average response latency in milliseconds")
    p99_latency_ms: float = Field(description="99th percentile latency in milliseconds")
    error_rate_percent: float = Field(description="Error rate percentage")
    requests_per_second: float = Field(description="Current requests per second")
    active_connections: int = Field(description="Number of active connections")
    cpu_usage_percent: float = Field(description="CPU usage percentage")
    memory_usage_percent: float = Field(description="Memory usage percentage")
    disk_usage_percent: float = Field(description="Disk usage percentage")
    services: list[ServiceStatus] = Field(description="Individual service statuses")
