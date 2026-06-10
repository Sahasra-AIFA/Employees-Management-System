from app.repository.employee_repository import create_employee, read_employee, update_employee, delete_employee, read_employees_by_department, total_employees


async def create_employee_service(employee, db):
    return await create_employee(employee, db)

async def read_employee_service(employee_id, db):
    return await read_employee(employee_id, db)
    
async def update_employee_service(employee_id, employee, db):
    return await update_employee(employee_id, employee, db)

async def delete_employee_service(employee_id, db):
    return await delete_employee(employee_id, db)

async def read_employees_by_department_service(department_name, db):
    return await read_employees_by_department(department_name, db)

async def total_employees_service(db):
    return await total_employees(db)
    
