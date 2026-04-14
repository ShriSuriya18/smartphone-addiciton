from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    age: int


class UsageCreate(BaseModel):
    user_id: int
    app_name: str
    time_spent: int