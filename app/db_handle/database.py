from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import Settings

DB_CONNECTION_STRING = Settings.DB_CONNECTION_STRING

engine = create_engine(DB_CONNECTION_STRING)
SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    # Import models here to ensure they're registered with Base
    from app.db_handle import department_model, employee_model, user_model
    Base.metadata.create_all(bind=engine)
