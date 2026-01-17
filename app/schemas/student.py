from sqlmodel import SQLModel

class StudentCreate(SQLModel):
    name: str
    age: int
    gender: str
    email:str

class StudentRead(SQLModel):
    id: int|None = None
    name: str
    age: int
    gender: str
    email:str

class StudentUpdate(SQLModel):
    name: str|None = None
    age: int|None = None
    gender: str|None = None
    email: str|None = None
