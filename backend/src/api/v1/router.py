from fastapi import APIRouter

from src.api.v1.auth import router as auth_router
from src.api.v1.users import router as users_router
from src.api.v1.departments import router as departments_router
from src.api.v1.positions import router as positions_router
from src.api.v1.employees import router as employees_router
from src.api.v1.attendance import router as attendance_router
from src.api.v1.leaves import router as leaves_router
from src.api.v1.salaries import router as salaries_router
from src.api.v1.performance import router as performance_router
from src.api.v1.dashboard import router as dashboard_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(users_router)
api_router.include_router(departments_router)
api_router.include_router(positions_router)
api_router.include_router(employees_router)
api_router.include_router(attendance_router)
api_router.include_router(leaves_router)
api_router.include_router(salaries_router)
api_router.include_router(performance_router)
api_router.include_router(dashboard_router)
