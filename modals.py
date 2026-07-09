from sqlalchemy import Integer , Column , create_engine  , String , Date
from sqlalchemy.orm import Session , sessionmaker , declarative_base
from database import get_db , Base , engine
import pandas as pd


class trans(Base):
    __tablename__ = "trans"
    id = Column(Integer , primary_key=True , index=True)
    money = Column(Integer , nullable= False)
    date = Column(Date , nullable= False)
    reason = Column(String , default= "reason was not given")
    priority = Column(String , nullable= False)
    income = Column(Integer , nullable= False)
    

Base.metadata.create_all(bind= engine)

def create_file():
    df = pd.read_sql_query("SELECT * FROM trans", engine)
    return df