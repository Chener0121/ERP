from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base


class Performance(Base):
    __tablename__ = "performance_reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employees.id"), nullable=False)
    reviewer_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    period: Mapped[str] = mapped_column(String(7), nullable=False)
    work_score: Mapped[int | None] = mapped_column(Integer)
    attitude_score: Mapped[int | None] = mapped_column(Integer)
    ability_score: Mapped[int | None] = mapped_column(Integer)
    teamwork_score: Mapped[int | None] = mapped_column(Integer)
    total_score: Mapped[float | None] = mapped_column(Numeric(5, 1))
    level: Mapped[str | None] = mapped_column(Enum("S", "A", "B", "C", "D"))
    comment: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Enum("draft", "submitted", "confirmed"), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    employee: Mapped["Employee"] = relationship(
        "Employee", foreign_keys=[employee_id], back_populates="performances"
    )
    reviewer: Mapped["User"] = relationship("User", foreign_keys=[reviewer_id])
