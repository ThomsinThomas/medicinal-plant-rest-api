from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="thomsin@123",   # your real password
    host="localhost",
    port=3306,
    database="plantdb",
)

engine = create_engine(connection_url)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()