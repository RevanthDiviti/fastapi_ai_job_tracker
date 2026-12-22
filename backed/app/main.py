from fastapi import FastAPI, Depends
from app.core.config import settings

from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text   # We can execute raw SQL queries

from app.db.session import get_db


app = FastAPI(title=settings.app_name)


@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API"}


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "databse": "ok"}


@app.get("/about")
async def about():
    return {"app": "Job Tracker", "Version":"1.0"}



async def get_time():
    return datetime.now().strftime("%H:%M:%S")


# Demo routes, only for learning Depends
@app.get("time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    #Get current time as text, like 14:15:20
    # now = datetime.now().strftime("%H:%M:%S")
    return {"time":now}


@app.get("/greeting")
async def greeting(now: Annotated[str, Depends(get_time)]):
    # The same line, copied again
    # now = datetime.now().strftime("%H:%M:%S")
    return {"message": f"Hello, it is {now}"}