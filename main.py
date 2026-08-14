from fastapi import FastAPI
from celery_app import add

app = FastAPI()



@app.get("/")
def dashboard():
    add.delay()
    return "task completed"