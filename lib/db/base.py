from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Replace this with your actual DB connection string
DATABASE_URL = "sqlite:///green_sol.db"  
# e.g. for MySQL → "mysql+pymysql://user:password@localhost/green_sol"

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

Base = declarative_base()
