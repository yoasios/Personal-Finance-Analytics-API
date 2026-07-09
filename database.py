from sqlalchemy import Integer , Column , create_engine 
from sqlalchemy.orm import Session , sessionmaker , declarative_base

engine = create_engine("sqlite:///./transaction.db" , echo=True)

sessionlocal = sessionmaker(bind = engine)

Base = declarative_base()

db = sessionlocal()

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally: db.close()    