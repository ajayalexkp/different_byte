from pydantic import BaseModel, EmailStr



class ContactFormCreate(BaseModel):
    name: str
    email: EmailStr
    message: str

    class Config:
        from_attributes = True
