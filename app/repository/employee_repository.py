from app.schemas.employee_schema import EmployeeCreate
from app.db_handle.employee_model import Employee

async def create_employee(employee: EmployeeCreate, db):
    db_employee = Employee(name=employee.name, email=employee.email, department_name=employee.department_name)
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


async def read_employee(employee_id: int, db):
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if db_employee is None:
        return {"error": "Employee not found"}
    return db_employee


async def update_employee(employee_id: int, employee: EmployeeCreate, db):
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if db_employee is None:
        return {"error": "Employee not found"}
    db_employee.name = employee.name
    db_employee.email = employee.email
    db_employee.department_name = employee.department_name
    db.commit()
    return {"message": "Employee updated successfully"}


async def delete_employee(employee_id: int, db):
    db_employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if db_employee is None:
        return {"error": "Employee not found"}
    db.delete(db_employee)
    db.commit()
    return {"message": "Employee deleted successfully"}


async def read_employees_by_department(department_name: str, db):
    employees = db.query(Employee).filter(Employee.department_name == department_name).all()
    return employees

async def total_employees(db):
    no_of_employees = db.query(Employee).count()
    return {"total_employees": no_of_employees}

