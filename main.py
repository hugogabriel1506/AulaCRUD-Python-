from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task CRUD API Hugo")


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    done: bool = False