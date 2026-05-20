from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    emp_no: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    gender: Mapped[str | None] = mapped_column(Enum("male", "female"))
    birth_date: Mapped[date | None] = mapped_column(Date)
    id_card: Mapped[str | None] = mapped_column(String(18))
    phone: Mapped[str | None] = mapped_column(String(20))
    email: Mapped[str | None] = mapped_column(String(100))
    address: Mapped[str | None] = mapped_column(String(255))
    avatar: Mapped[str | None] = mapped_column(String(255))
    department_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("departments.id"))
    position_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("positions.id"))
    hire_date: Mapped[date] = mapped_column(Date, nullable=False)
    leave_date: Mapped[date | None] = mapped_column(Date)
    status: Mapped[str] = mapped_column(Enum("active", "inactive", "resigned"), default="active")
    education: Mapped[str | None] = mapped_column(
        Enum("high_school", "college", "bachelor", "master", "phd")
    )
    emergency_contact: Mapped[str | None] = mapped_column(String(50))
    emergency_phone: Mapped[str | None] = mapped_column(String(20))
    remark: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())

    department: Mapped["Department | None"] = relationship("Department", back_populates="employees")
    position: Mapped["Position | None"] = relationship("Position", back_populates="employees")
    attendances: Mapped[list["Attendance"]] = relationship("Attendance", back_populates="employee")
    leaves: Mapped[list["Leave"]] = relationship("Leave", back_populates="employee")
    salaries: Mapped[list["Salary"]] = relationship("Salary", back_populates="employee")
    performances: Mapped[list["Performance"]] = relationship(
        "Performance", foreign_keys="Performance.employee_id", back_populates="employee"
    )
