from app.schemas.department_schema import DepartmentCreate
from app.db_handle.department_model import Department

async def create_department(department: DepartmentCreate, db):
    db_department = Department(name=department.name)
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

async def read_department(department_id: int, db):
    db_department = db.query(Department).filter(Department.id == department_id).first()
    if db_department is None:
        return {"error": "Department not found"}
    return db_department

async def delete_department(department_id: int, db):
    db_department = db.query(Department).filter(Department.id == department_id).first()
    if db_department is None:
        return {"error": "Department not found"}
    db.delete(db_department)
    db.commit()
    return {"message": "Department deleted successfully"}

async def total_departments(db):
    no_of_departments = db.query(Department).count()
    return {"total_departments": no_of_departments}
