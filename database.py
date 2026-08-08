from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
# from sqlalchemy.ext.declarative import declarative_base     ## old version <2.0

SQLALCHEMY_DATABASE_URL = "sqlite:///./test1.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False,"timeout": 30},pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



# Base = declarative_base()        ## old version <2.0
# ✅ New Declarative Base Model Class
class Base(DeclarativeBase):
    pass


# FastAPI Dependency
def get_db():
    db=SessionLocal()
    try:    
        yield db
    finally:
        db.close()

