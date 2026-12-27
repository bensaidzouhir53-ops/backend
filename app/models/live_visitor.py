from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class LiveVisitorSession(Base):
    """One open storefront tab. Counted live only while heartbeats keep arriving."""

    __tablename__ = "live_visitor_sessions"

    session_id: Mapped[str] = mapped_column(String(100), primary_key=True)
    visitor_id: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    page_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    last_seen_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        index=True,
    )
    left_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
