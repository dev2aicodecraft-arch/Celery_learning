from celery import Celery
import time


app = Celery(
    "tasks",
    broker = "redis://localhost:6379/0",
    backend = "redis://localhost:6379/1"
)


@app.task
def add():

    print("vikas ")
    time.sleep(5)
    print("dnsfe eei djfowie")