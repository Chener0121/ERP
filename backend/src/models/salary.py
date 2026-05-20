from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base


class Salary(Base):
    __tablename__ = "salaries"
    __table_args__ = (UniqueConstraint("employee_id", "year_month", name="uq_salary_emp_month"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employees.id"), nullable=False)
    year_month: Mapped[str] = mapped_column(String(7), nullable=False)
    base_salary: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    position_allowance: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    meal_allowance: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    transport_allowance: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    overtime_pay: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    bonus: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    absence_deduction: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    insurance: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    tax: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    gross_salary: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    net_salary: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    status: Mapped[str] = mapped_column(Enum("draft", "confirmed", "paid"), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    employee: Mapped["Employee"] = relationship("Employee", back_populates="salaries")
