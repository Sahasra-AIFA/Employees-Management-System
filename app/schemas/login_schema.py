from pydantic import BaseModel, Field

class Login(BaseModel):
    username: str
    password: str = Field(
        min_length=8,
        max_length=72
    )
