from pydantic import BaseModel
from datetime import date
#add user

class add_user(BaseModel):
   id : int
   count : int 
   date :   date
   reason : str 
   priority : str = "low"
   income : int

class Config:
   orm_mode = True