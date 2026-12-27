"""Live storefront presence: heartbeat while the tab is open, drop on leave/timeout."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

# Heartbeats arrive every 10s. 25s covers one missed beat, then the visitor is gone.
LIVE_WINDOW_SECONDS = 25
STALE_ROW_HOURS = 6


def _now() -> datetime:
    return datetime.now(tz=timezone.utc)


async def record_presence(
    db: AsyncSession,
    *,
    visitor_id: str,
    session_id: str,
    page_url: str | None,
    action: str,
) -> None:
    now = _now()
    if action == "leave":
        await db.execute(
            text(
                """
                INSERT INTO live_visitor_sessions
                    (session_id, visitor_id, page_url, last_seen_at, left_at)
                VALUES
                    (:session_id, :visitor_id, :page_url, :now, :now)
                ON CONFLICT (session_id) DO UPDATE SET
                    visitor_id = EXCLUDED.visitor_id,
                    page_url = COALESCE(EXCLUDED.page_url, live_visitor_sessions.page_url),
                    last_seen_at = EXCLUDED.last_seen_at,
                    left_at = EXCLUDED.left_at
                """
            ),
            {
                "session_id": session_id,
                "visitor_id": visitor_id,
                "page_url": page_url,
                "now": now,
            },
        )
    else:
        await db.execute(
            text(
                """
                INSERT INTO live_visitor_sessions
                    (session_id, visitor_id, page_url, last_seen_at, left_at)
                VALUES
                    (:session_id, :visitor_id, :page_url, :now, NULL)
                ON CONFLICT (session_id) DO UPDATE SET
                    visitor_id = EXCLUDED.visitor_id,
                    page_url = COALESCE(EXCLUDED.page_url, live_visitor_sessions.page_url),
                    last_seen_at = EXCLUDED.last_seen_at,
                    left_at = NULL
                """
            ),
            {
                "session_id": session_id,
                "visitor_id": visitor_id,
                "page_url": page_url,
                "now": now,
            },
        )

    await db.execute(
        text(
            """
            DELETE FROM live_visitor_sessions
            WHERE last_seen_at < :cutoff
            """
        ),
        {"cutoff": now - timedelta(hours=STALE_ROW_HOURS)},
    )
    await db.commit()


async def count_live_visitors(db: AsyncSession) -> dict[str, int]:
    cutoff = _now() - timedelta(seconds=LIVE_WINDOW_SECONDS)
    row = (
        await db.execute(
            text(
                """
                SELECT
                    COUNT(DISTINCT visitor_id) AS visitors,
                    COUNT(*) AS sessions
                FROM live_visitor_sessions
                WHERE left_at IS NULL
                  AND last_seen_at >= :cutoff
                """
            ),
            {"cutoff": cutoff},
        )
    ).mappings().one()
    return {
        "live_visitors": int(row["visitors"] or 0),
        "live_sessions": int(row["sessions"] or 0),
        "window_seconds": LIVE_WINDOW_SECONDS,
    }
