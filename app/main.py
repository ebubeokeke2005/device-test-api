from fastapi import FastAPI

app = FastAPI(title="Device Test Tracker")

@app.get("/health")
def health():
    return {"status": "ok"}