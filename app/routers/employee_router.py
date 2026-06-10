from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.db_handle.database import get_db
from app.schemas.employee_schema import EmployeeCreate
from app.service.employee_service import (
    create_employee_service,
    read_employee_service,
    update_employee_service,
    delete_employee_service,
    read_employees_by_department_service,
    total_employees_service
)
from app.middleware.auth import get_current_user

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.post("/")
async def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await create_employee_service(employee, db)


@router.get("/{employee_id}")
async def read_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await read_employee_service(employee_id, db)


@router.put("/{employee_id}")
async def update_employee(
    employee_id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await update_employee_service(employee_id, employee, db)


@router.delete("/{employee_id}")
async def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await delete_employee_service(employee_id, db)


@router.get("/department/{department_name}")
async def read_employees_by_department(
    department_name: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await read_employees_by_department_service(department_name, db)

@router.get('/total_employees')
async def total_employees(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await total_employees_service(db)
