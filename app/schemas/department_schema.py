from pydantic import BaseModel,Field
class DepartmentBase(BaseModel):
    name: str

class Department(DepartmentBase):
    id: int

    class Config:
        from_attributes = True

class DepartmentCreate(DepartmentBase):
    pass
