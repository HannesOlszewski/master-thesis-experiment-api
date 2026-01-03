import asyncio
import random
import uuid
from collections.abc import AsyncGenerator
from datetime import datetime

from app.models.events import (
    AlertEvent,
    MetricChangeEvent,
    NewTransactionEvent,
    SystemStatusEvent,
    UserActivityEvent,
)


class EventGenerator:
    """Generates random SSE events for live updates."""

    EVENT_TYPES = [
        "new_transaction",
        "metric_change",
        "alert",
        "user_activity",
        "system_status",
    ]

    FIRST_NAMES = [
        "Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry",
    ]
    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
    ]
    METRICS = [
        "active_users", "requests_per_second", "error_rate", "latency_ms",
        "conversion_rate", "revenue_hourly", "signups_hourly",
    ]
    SERVICES = ["API Gateway", "Database", "Cache", "Queue", "Storage", "Auth"]
    PRODUCTS = [
        "Pro Subscription", "Enterprise Plan", "Starter Kit", "Premium Add-on",
    ]

    async def generate_events(self) -> AsyncGenerator[dict, None]:
        """Generate random events at random intervals."""
        while True:
            # Random delay between 1-5 seconds
            delay = random.uniform(1, 5)
            await asyncio.sleep(delay)

            event_type = random.choice(self.EVENT_TYPES)
            event = self._create_event(event_type)

            yield {
                "event": event_type,
                "data": event.model_dump_json(),
            }

    def _create_event(
        self, event_type: str
    ) -> (
        NewTransactionEvent
        | MetricChangeEvent
        | AlertEvent
        | UserActivityEvent
        | SystemStatusEvent
    ):
        generators = {
            "new_transaction": self._generate_transaction,
            "metric_change": self._generate_metric_change,
            "alert": self._generate_alert,
            "user_activity": self._generate_user_activity,
            "system_status": self._generate_system_status,
        }
        return generators[event_type]()

    def _generate_transaction(self) -> NewTransactionEvent:
        return NewTransactionEvent(
            event_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            transaction_id=f"TXN-{uuid.uuid4().hex[:8].upper()}",
            amount=round(random.uniform(10, 500), 2),
            currency="USD",
            user_id=f"USR-{random.randint(1000, 9999)}",
        )

    def _generate_metric_change(self) -> MetricChangeEvent:
        metric = random.choice(self.METRICS)
        old_value = random.uniform(10, 1000)
        change = random.uniform(-0.2, 0.2)  # -20% to +20%
        new_value = old_value * (1 + change)

        return MetricChangeEvent(
            event_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            metric_name=metric,
            old_value=round(old_value, 2),
            new_value=round(new_value, 2),
            change_percent=round(change * 100, 2),
        )

    def _generate_alert(self) -> AlertEvent:
        severity = random.choices(
            ["info", "warning", "error", "critical"],
            weights=[0.5, 0.3, 0.15, 0.05],
        )[0]

        alerts = {
            "info": [
                ("Scheduled Maintenance", "System maintenance scheduled for tonight"),
                ("New Feature", "New dashboard features are now available"),
                ("Update Available", "A new version is available for update"),
            ],
            "warning": [
                ("High Traffic", "Unusually high traffic detected"),
                ("Rate Limit", "Approaching rate limit threshold"),
                ("Disk Space", "Disk usage above 80%"),
            ],
            "error": [
                ("API Error", "Elevated error rate on API endpoints"),
                ("Database Slow", "Database queries taking longer than expected"),
                ("Cache Miss", "High cache miss rate detected"),
            ],
            "critical": [
                ("Service Down", "Critical service unavailable"),
                ("Security Alert", "Potential security incident detected"),
                ("Data Sync", "Data synchronization failed"),
            ],
        }

        title, message = random.choice(alerts[severity])
        source = random.choice(self.SERVICES)

        return AlertEvent(
            event_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            severity=severity,
            title=title,
            message=message,
            source=source,
        )

    def _generate_user_activity(self) -> UserActivityEvent:
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        user_name = f"{first} {last}"

        activities = [
            ("login", f"{user_name} logged in"),
            ("logout", f"{user_name} logged out"),
            ("purchase", f"{user_name} purchased {random.choice(self.PRODUCTS)}"),
            ("signup", f"{user_name} created an account"),
            ("settings", f"{user_name} updated their settings"),
            ("api_key", f"{user_name} generated a new API key"),
        ]

        activity_type, description = random.choice(activities)

        return UserActivityEvent(
            event_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            activity_type=activity_type,
            user_id=f"USR-{random.randint(1000, 9999)}",
            user_name=user_name,
            description=description,
        )

    def _generate_system_status(self) -> SystemStatusEvent:
        service = random.choice(self.SERVICES)
        status = random.choices(
            ["healthy", "degraded", "recovered"],
            weights=[0.6, 0.2, 0.2],
        )[0]

        messages = {
            "healthy": f"{service} is operating normally",
            "degraded": f"{service} is experiencing degraded performance",
            "recovered": f"{service} has recovered from previous issues",
        }

        return SystemStatusEvent(
            event_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            service_name=service,
            status=status,
            message=messages[status],
        )
