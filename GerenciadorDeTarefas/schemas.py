from pydantic import BaseModel, EmailStr


class UseresSchemas(BaseModel):
    nome: str
    email: EmailStr
    senha: str


class UseresPublic(BaseModel):
    id: int
    nome: str
    email: EmailStr


class UserDB(BaseModel):
    id: int
    nome: str
    email: str
    senha: str


class UserList(BaseModel):
    users: list[UseresPublic]


class Message(BaseModel):
    message: str
