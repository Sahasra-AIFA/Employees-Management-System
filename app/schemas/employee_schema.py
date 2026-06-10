from pydantic import BaseModel

class EmployeeBase(BaseModel):
    name: str
    email: str
    department_name: str

class Employee(EmployeeBase):
    id: int

    class Config:
         from_attributes= True

class EmployeeCreate(EmployeeBase):
    pass