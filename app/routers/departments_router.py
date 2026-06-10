from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db_handle.database import get_db
from app.schemas.department_schema import DepartmentCreate
from app.service.departments_service import (
    create_departments_service,
    read_departments_service,
    delete_departments_service,
    total_departments_service
)
from app.middleware.auth import get_current_user

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)

@router.post("/")
async def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await create_departments_service(department, db)


@router.get("/{department_id}")
async def read_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await read_departments_service(department_id, db)

@router.delete("/{department_id}")
async def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await delete_departments_service(department_id, db)

@router.get("/total_departments")
async def total_departments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await total_departments_service(db)
