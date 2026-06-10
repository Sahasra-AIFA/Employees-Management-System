from sqlalchemy import Column, Integer, String, ForeignKey
from .database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    department_name = Column(String, ForeignKey("departments.name"), index=True)
