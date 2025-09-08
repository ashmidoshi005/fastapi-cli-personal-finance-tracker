from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.controllers.income_management import IncomeManager
from src.database.database import SessionLocal


router = APIRouter(prefix="/incomes", tags=["Incomes"])

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=dict)
def add_income(amount: float, source: str, date: str, db: Session = Depends(get_db)):
    manager = IncomeManager(db)
    income = manager.add_income(amount, source, date)
    return {"message": "Income added successfully", "income": {"id": income.id, "source": income.source, "amount": income.amount, "date": income.date}}


@router.get("/", response_model=list)
def view_incomes(db: Session = Depends(get_db)):
    manager = IncomeManager(db)
    incomes = manager.view_income()
    return [{"id": inc.id, "source": inc.source, "amount": inc.amount, "date": inc.date} for inc in incomes]


@router.put("/{income_id}", response_model=dict)
def update_income(income_id: int, amount: float = None, source: str = None, date: str = None, db: Session = Depends(get_db)):
    manager = IncomeManager(db)
    updated = manager.update_income(income_id, amount, source, date)
    if not updated:
        raise HTTPException(status_code=404, detail="Income not found")
    return {"message": "Income updated", "income": {"id": updated.id, "source": updated.source, "amount": updated.amount, "date": updated.date}}


@router.delete("/{income_id}", response_model=dict)
def delete_income(income_id: int, db: Session = Depends(get_db)):
    manager = IncomeManager(db)
    if not manager.delete_income(income_id):
        raise HTTPException(status_code=404, detail="Income not found")
    return {"message": f"Income {income_id} deleted successfully"}
