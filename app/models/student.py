from sqlmodel import SQLModel, Field

class Student(SQLModel, table = True):
    __tablename__="students"

    id : int | None = Field(default=None, primary_key=True)
    name : str
    age : int
    gender : str
    email : str