from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import pandas as pd

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/") 
def home():
    return FileResponse("static/html/index.html")

@app.get("/menu") 
def menu():
    return FileResponse("static/html/menu.html")

@app.get("/api/vai-menu")
def vai_menu():
    return {"pagina": "/menu"}

