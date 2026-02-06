 
from fastapi import FastAPI

app = FastAPI(title="ParkiVision API")

@app.get("/")
def root():
    return {"status": "ParkiVision backend is running"}
