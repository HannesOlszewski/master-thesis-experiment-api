from fastapi import APIRouter, Depends
from sse_starlette.sse import EventSourceResponse

from app.auth.combined import AuthInfo, authenticate
from app.services.event_generator import EventGenerator

router = APIRouter(prefix="/api", tags=["Events"])
event_generator = EventGenerator()


@router.get(
    "/events",
    summary="Live Updates Stream",
    description="Server-Sent Events stream for real-time dashboard updates. "
    "Events are generated at random intervals (1-5 seconds).",
    responses={
        200: {
            "description": "SSE stream established",
            "content": {"text/event-stream": {}},
        },
        401: {"description": "Authentication required"},
    },
)
async def stream_events(
    auth: AuthInfo = Depends(authenticate),
) -> EventSourceResponse:
    """
    Stream live dashboard updates via Server-Sent Events.

    Requires authentication via:
    - API Key: Include `X-API-Key` header
    - OAuth2: Include `Authorization: Bearer <token>` header

    Events include:
    - **new_transaction**: New financial transactions
    - **metric_change**: Dashboard metric updates (value changes)
    - **alert**: System alerts and notifications (info/warning/error/critical)
    - **user_activity**: User actions and events
    - **system_status**: Service health updates

    Events are sent at random intervals between 1-5 seconds.
    Each event contains an event_id, timestamp, and event-specific data.
    """
    return EventSourceResponse(event_generator.generate_events())
