from fastapi import FastAPI

from app import models
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Device Test Tracker")


@app.get("/health")
def health():
    return {"status": "ok"}