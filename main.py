from fastapi import FastAPI,Query,Path,Body
import uvicorn
from typing import Annotated
from pydantic import BaseModel



app = FastAPI()

@app.get("/createtodo")
def createtodo():
    print("Creating todo")
    return {"creating todo"}
@app.post("/posttodooo")
def posttodo():
    print("posting todo")
    return {"posting todo"}

@app.put("/puttodooo")
def puttodo():
    print("putting todo")
    return {"putting todo"}
@app.delete("/deletettodooo")
def deletetodo():
    print("deleting todo")
    return {"deleting todo"}

@app.get("/pathparams/{id}")
def tests(id:str):
    return id

@app.put("/putparams")
def test(name:str):
    return name

@app.get("/putparams")
def testing (name: Annotated [str,Query(max_length=6 , min_length=3)]):
    return name

class col(BaseModel):
    id:str
    name:str
    email:str

@app.post("/bodyapi")
def testing(userdata:col):
    return userdata