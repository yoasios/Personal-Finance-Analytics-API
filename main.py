from sqlalchemy import Integer , Column , create_engine  , String
from sqlalchemy.orm import Session , sessionmaker , declarative_base
from modals import trans , create_file 
from schemas import add_user
from database import get_db 
from fastapi import FastAPI , Depends , HTTPException
import pandas as pd


app = FastAPI()

#first get all transaction
@app.get("/get_all")
def view (db : Session = Depends(get_db)):
    all = db.query(trans).all()
    return all

#get specifg transaction
@app.get("/get/{id1}")
def view_one (id1 : int , db : Session = Depends(get_db)):
    one = db.query(trans).filter(trans.id == id1).first() 
    if not one :
        raise HTTPException(status_code= 404 , detail= "id not found")
    else:
        return one
    
#add transaction
@app.post("/add")
def add (user : add_user , db : Session = Depends(get_db)):
    new = trans(id = user.id , count = user.count , date = user.date 
                , reason = user.reason , priority = user.priority , income = user.income)
    db.add(new)
    db.commit()
    return new

#put transaction
@app.put("/put/{change1}")
def replace (change1 : int , change : add_user , db : Session = Depends(get_db)):
    user = db.query(trans).filter(trans.id == change1).first()
    if not user : 
        raise HTTPException (status_code= 404 , detail= "user not found")
    
    else:
        
            user.id = change.id
            user.count = change.count
            user.date = change.date
            user.reason = change.reason
            user.priority = change.priority
            user.income = change.income
            db.commit()


@app.delete("/delete/{del1}")
def del1 (del1 : int , db : Session = Depends(get_db)):
    del1_user = db.query(trans).filter(trans.id == del1).first()
    if not del1_user :
        raise HTTPException (status_code= 404 , detail= "user not found")
    else :
        db.delete(del1_user)
        db.commit()

@app.get("/summary")
def summary ():
   df = create_file()
   total_income = df["income"].sum()
   total_expenses = df["money"].sum()
   net_balance = df["income"].sum() - df["money"].sum()
   return {
    "total_income": total_income,
    "total_expenses": total_expenses,
    "net_balance": net_balance
}

@app.get("/category_summary")
def category_summary():
    df = create_file()
    summary = df.groupby("reason")["money"].sum()
    return ["your category summary is" , [summary]]

@app.get("/top_spending_day")
def top_spending_day ():
    df = create_file()
    grouped = df.groupby("date")["money"].sum()
    top_day = grouped.idxmax()
    top_value = grouped.max()
    return ["your top_spending_day is" ,[top_day] , [top_value]]

@app.get("/average_daily_expense")
def average_daily_expense():
    df = create_file()
    daily = df.groupby("date")["money"].sum()
    average = daily.mean()
    return["your daily average-daily-expense is" , [average]]