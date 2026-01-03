import random
import uuid
from datetime import date, datetime, timedelta

from app.config import settings
from app.models.activity import ActivityData, ActivityItem, TopItem
from app.models.charts import (
    BarChartData,
    ChartsData,
    DatasetItem,
    FunnelStage,
    LineGraphData,
    PieChartSegment,
)
from app.models.dashboard import DashboardMetadata, DashboardResponse
from app.models.financial import FinancialData, RevenueMetrics, Transaction
from app.models.geographic import GeographicData, RegionData
from app.models.system_health import ServiceStatus, SystemHealthMetrics
from app.models.time_series import DataPoint, TimeSeriesData
from app.models.user_stats import UserGrowthMetrics, UserStatistics


class DashboardDataGenerator:
    """Generates realistic demo dashboard data."""

    FIRST_NAMES = [
        "Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry",
        "Ivy", "Jack", "Kate", "Leo", "Mia", "Noah", "Olivia", "Paul",
    ]
    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
        "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Wilson", "Anderson",
    ]
    PRODUCTS = [
        "Pro Subscription", "Enterprise Plan", "Starter Kit", "Premium Add-on",
        "API Access", "Storage Upgrade", "Team License", "Analytics Suite",
    ]
    PAGES = [
        "/dashboard", "/settings", "/profile", "/analytics", "/billing",
        "/api-docs", "/integrations", "/team", "/reports", "/help",
    ]
    SERVICES = ["API Gateway", "Database", "Cache", "Queue", "Storage", "Auth Service"]
    COUNTRIES = [
        ("United States", "US"), ("United Kingdom", "GB"), ("Germany", "DE"),
        ("France", "FR"), ("Canada", "CA"), ("Australia", "AU"),
        ("Japan", "JP"), ("Brazil", "BR"), ("India", "IN"), ("Netherlands", "NL"),
    ]
    CONTINENTS = ["North America", "Europe", "Asia", "South America", "Oceania", "Africa"]

    def generate_dashboard(self) -> DashboardResponse:
        """Generate complete dashboard data."""
        return DashboardResponse(
            metadata=self._generate_metadata(),
            user_statistics=self._generate_user_stats(),
            financial=self._generate_financial(),
            time_series=self._generate_time_series(),
            system_health=self._generate_system_health(),
            geographic=self._generate_geographic(),
            activity=self._generate_activity(),
            charts=self._generate_charts(),
        )

    def _generate_metadata(self) -> DashboardMetadata:
        return DashboardMetadata(
            generated_at=datetime.utcnow(),
            data_freshness="real-time",
            api_version=settings.api_version,
        )

    def _generate_user_stats(self) -> UserStatistics:
        total = random.randint(50000, 100000)
        return UserStatistics(
            total_users=total,
            active_users=int(total * random.uniform(0.3, 0.5)),
            new_users_today=random.randint(100, 500),
            new_users_this_week=random.randint(1000, 3000),
            new_users_this_month=random.randint(5000, 15000),
            growth=UserGrowthMetrics(
                daily_growth_percent=round(random.uniform(-2, 5), 2),
                weekly_growth_percent=round(random.uniform(0, 10), 2),
                monthly_growth_percent=round(random.uniform(5, 20), 2),
            ),
            average_session_duration_minutes=round(random.uniform(5, 25), 1),
            retention_rate_percent=round(random.uniform(60, 85), 1),
        )

    def _generate_financial(self) -> FinancialData:
        total_revenue = random.uniform(500000, 2000000)
        num_transactions = random.randint(5000, 20000)

        return FinancialData(
            revenue=RevenueMetrics(
                total_revenue=round(total_revenue, 2),
                revenue_today=round(random.uniform(5000, 20000), 2),
                revenue_this_week=round(random.uniform(50000, 150000), 2),
                revenue_this_month=round(random.uniform(150000, 500000), 2),
                average_transaction_value=round(total_revenue / num_transactions, 2),
                total_transactions=num_transactions,
                currency="USD",
            ),
            recent_transactions=self._generate_transactions(10),
            pending_amount=round(random.uniform(1000, 10000), 2),
            refund_rate_percent=round(random.uniform(1, 5), 2),
        )

    def _generate_transactions(self, count: int) -> list[Transaction]:
        transactions = []
        now = datetime.utcnow()
        for i in range(count):
            transactions.append(
                Transaction(
                    id=f"TXN-{uuid.uuid4().hex[:8].upper()}",
                    amount=round(random.uniform(10, 500), 2),
                    currency="USD",
                    type=random.choice(["purchase", "subscription", "refund"]),
                    timestamp=now - timedelta(minutes=random.randint(1, 1440)),
                    user_id=f"USR-{random.randint(1000, 9999)}",
                    status=random.choice(["completed", "completed", "completed", "pending"]),
                )
            )
        return sorted(transactions, key=lambda t: t.timestamp, reverse=True)

    def _generate_time_series(self) -> TimeSeriesData:
        today = date.today()
        now = datetime.utcnow()

        return TimeSeriesData(
            daily_active_users=[
                DataPoint(
                    timestamp=today - timedelta(days=i),
                    value=random.randint(15000, 35000),
                )
                for i in range(30)
            ][::-1],
            daily_revenue=[
                DataPoint(
                    timestamp=today - timedelta(days=i),
                    value=round(random.uniform(5000, 25000), 2),
                )
                for i in range(30)
            ][::-1],
            weekly_signups=[
                DataPoint(
                    timestamp=today - timedelta(weeks=i),
                    value=random.randint(1000, 5000),
                )
                for i in range(12)
            ][::-1],
            monthly_revenue=[
                DataPoint(
                    timestamp=date(today.year, max(1, today.month - i), 1),
                    value=round(random.uniform(150000, 500000), 2),
                )
                for i in range(12)
            ][::-1],
            hourly_requests=[
                DataPoint(
                    timestamp=now - timedelta(hours=i),
                    value=random.randint(1000, 10000),
                )
                for i in range(24)
            ][::-1],
        )

    def _generate_system_health(self) -> SystemHealthMetrics:
        services = [
            ServiceStatus(
                name=name,
                status=random.choices(
                    ["healthy", "degraded", "down"],
                    weights=[0.9, 0.08, 0.02],
                )[0],
                uptime_percent=round(random.uniform(99.0, 99.99), 2),
                last_check=datetime.utcnow() - timedelta(seconds=random.randint(1, 60)),
            )
            for name in self.SERVICES
        ]

        # Determine overall status based on services
        statuses = [s.status for s in services]
        if "down" in statuses:
            overall = "critical"
        elif "degraded" in statuses:
            overall = "degraded"
        else:
            overall = "healthy"

        return SystemHealthMetrics(
            overall_status=overall,
            uptime_percent=round(random.uniform(99.5, 99.99), 2),
            average_latency_ms=round(random.uniform(20, 100), 1),
            p99_latency_ms=round(random.uniform(150, 500), 1),
            error_rate_percent=round(random.uniform(0.01, 1.0), 3),
            requests_per_second=round(random.uniform(100, 1000), 1),
            active_connections=random.randint(500, 5000),
            cpu_usage_percent=round(random.uniform(20, 70), 1),
            memory_usage_percent=round(random.uniform(40, 80), 1),
            disk_usage_percent=round(random.uniform(30, 60), 1),
            services=services,
        )

    def _generate_geographic(self) -> GeographicData:
        total_users = random.randint(50000, 100000)

        # Generate country data
        countries = []
        remaining = total_users
        for i, (country, code) in enumerate(self.COUNTRIES[:7]):
            if i == 6:
                users = remaining
            else:
                users = int(remaining * random.uniform(0.1, 0.3))
                remaining -= users
            countries.append(
                RegionData(
                    region=country,
                    country_code=code,
                    users=users,
                    revenue=round(users * random.uniform(10, 50), 2),
                    percentage_of_total=round(users / total_users * 100, 1),
                )
            )
        countries.sort(key=lambda x: x.users, reverse=True)

        # Generate continent data
        users_by_continent = {
            continent: random.randint(5000, 30000) for continent in self.CONTINENTS
        }

        return GeographicData(
            top_countries=countries,
            top_regions=countries[:5],
            users_by_continent=users_by_continent,
        )

    def _generate_activity(self) -> ActivityData:
        now = datetime.utcnow()

        # Recent activity
        activity_types = ["login", "purchase", "signup", "settings_change", "api_call"]
        recent = []
        for i in range(15):
            first = random.choice(self.FIRST_NAMES)
            last = random.choice(self.LAST_NAMES)
            activity_type = random.choice(activity_types)
            descriptions = {
                "login": f"{first} {last} logged in",
                "purchase": f"{first} {last} purchased {random.choice(self.PRODUCTS)}",
                "signup": f"{first} {last} created an account",
                "settings_change": f"{first} {last} updated settings",
                "api_call": f"{first} {last} made an API request",
            }
            recent.append(
                ActivityItem(
                    id=f"ACT-{uuid.uuid4().hex[:8]}",
                    type=activity_type,
                    user_id=f"USR-{random.randint(1000, 9999)}",
                    user_name=f"{first} {last}",
                    description=descriptions[activity_type],
                    timestamp=now - timedelta(minutes=random.randint(1, 60)),
                )
            )
        recent.sort(key=lambda x: x.timestamp, reverse=True)

        # Top products
        top_products = [
            TopItem(
                id=f"PROD-{i+1}",
                name=product,
                value=round(random.uniform(10000, 100000), 2),
                change_percent=round(random.uniform(-10, 30), 1),
                rank=i + 1,
            )
            for i, product in enumerate(random.sample(self.PRODUCTS, 5))
        ]

        # Top users
        top_users = [
            TopItem(
                id=f"USR-{random.randint(1000, 9999)}",
                name=f"{random.choice(self.FIRST_NAMES)} {random.choice(self.LAST_NAMES)}",
                value=random.randint(50, 500),
                change_percent=round(random.uniform(-5, 25), 1),
                rank=i + 1,
            )
            for i in range(5)
        ]

        # Top pages
        top_pages = [
            TopItem(
                id=f"PAGE-{i+1}",
                name=page,
                value=random.randint(1000, 50000),
                change_percent=round(random.uniform(-10, 20), 1),
                rank=i + 1,
            )
            for i, page in enumerate(random.sample(self.PAGES, 5))
        ]

        return ActivityData(
            recent_activity=recent,
            top_products=top_products,
            top_users=top_users,
            top_pages=top_pages,
        )

    def _generate_charts(self) -> ChartsData:
        colors = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444", "#8B5CF6", "#EC4899"]

        # User distribution pie chart
        user_types = [
            ("Free", random.randint(30000, 50000)),
            ("Pro", random.randint(10000, 20000)),
            ("Enterprise", random.randint(2000, 5000)),
            ("Trial", random.randint(5000, 10000)),
        ]
        total = sum(v for _, v in user_types)
        user_distribution = [
            PieChartSegment(
                label=label,
                value=value,
                percentage=round(value / total * 100, 1),
                color=colors[i],
            )
            for i, (label, value) in enumerate(user_types)
        ]

        # Revenue by category pie chart
        categories = [
            ("Subscriptions", random.uniform(200000, 400000)),
            ("One-time", random.uniform(50000, 150000)),
            ("Add-ons", random.uniform(30000, 80000)),
            ("Services", random.uniform(20000, 60000)),
        ]
        total = sum(v for _, v in categories)
        revenue_by_category = [
            PieChartSegment(
                label=label,
                value=round(value, 2),
                percentage=round(value / total * 100, 1),
                color=colors[i],
            )
            for i, (label, value) in enumerate(categories)
        ]

        # Monthly comparison bar chart
        months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        monthly_bar = BarChartData(
            labels=months,
            datasets=[
                DatasetItem(
                    label="Revenue",
                    data=[round(random.uniform(150000, 300000), 2) for _ in months],
                    color="#3B82F6",
                ),
                DatasetItem(
                    label="Expenses",
                    data=[round(random.uniform(80000, 150000), 2) for _ in months],
                    color="#EF4444",
                ),
            ],
        )

        # Performance trends line graph
        weeks = [f"Week {i+1}" for i in range(8)]
        performance_line = LineGraphData(
            labels=weeks,
            datasets=[
                DatasetItem(
                    label="Response Time (ms)",
                    data=[round(random.uniform(50, 150), 1) for _ in weeks],
                    color="#10B981",
                ),
                DatasetItem(
                    label="Error Rate (%)",
                    data=[round(random.uniform(0.1, 2.0), 2) for _ in weeks],
                    color="#EF4444",
                ),
            ],
        )

        # Conversion funnel
        visitors = random.randint(100000, 200000)
        funnel = [
            FunnelStage(stage="Visitors", value=visitors, percentage=100.0),
            FunnelStage(
                stage="Signups",
                value=int(visitors * 0.15),
                percentage=15.0,
            ),
            FunnelStage(
                stage="Activated",
                value=int(visitors * 0.08),
                percentage=8.0,
            ),
            FunnelStage(
                stage="Paying",
                value=int(visitors * 0.03),
                percentage=3.0,
            ),
        ]

        return ChartsData(
            user_distribution_pie=user_distribution,
            revenue_by_category_pie=revenue_by_category,
            monthly_comparison_bar=monthly_bar,
            performance_trends_line=performance_line,
            conversion_funnel=funnel,
        )
