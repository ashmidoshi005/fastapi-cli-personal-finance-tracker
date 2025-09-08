from fastapi import FastAPI
from src.api.routers import incomes, expenses

app = FastAPI(title="Finance Tracker API", version="1.0")

app.include_router(incomes.router)
app.include_router(expenses.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Finance Tracker API!"}
