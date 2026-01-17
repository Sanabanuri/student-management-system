from sqlmodel import SQLModel, create_engine, Session

database_url = "sqlite:///student.db"
engine = create_engine(database_url, connect_args={"check_same_thread": False})

def get_session():
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()