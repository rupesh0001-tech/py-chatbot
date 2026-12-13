from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name : str
    email: EmailStr
    password: str

    class Config:
        orm_mode = True


class LoginUser(BaseModel): 
    email : EmailStr
    password: str

    