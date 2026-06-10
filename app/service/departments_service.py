from app.repository.departments_repository import create_department, read_department, delete_department, total_departments

async def create_departments_service(department, db):
    return await create_department(department, db)

async def read_departments_service(department_id, db):
    return await read_department(department_id, db)

async def delete_departments_service(department_id, db):
    return await delete_department(department_id, db)

async def total_departments_service(db):
    return await total_departments(db)


