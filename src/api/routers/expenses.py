from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.controllers.expense_management import ExpenseManager
from src.database.database import SessionLocal


router = APIRouter(prefix="/expenses", tags=["Expenses"])

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=dict)
def add_expense(amount: float, category: str, date: str, db: Session = Depends(get_db)):
    manager = ExpenseManager(db)
    expense = manager.add_expense(amount, category, date)
    return {"message": "Expense added successfully", "expense": {"id": expense.id, "category": expense.category, "amount": expense.amount, "date": expense.date}}


@router.get("/", response_model=list)
def view_expenses(db: Session = Depends(get_db)):
    manager = ExpenseManager(db)
    expenses = manager.view_expenses()
    return [{"id": exp.id, "category": exp.category, "amount": exp.amount, "date": exp.date} for exp in expenses]


@router.put("/{expense_id}", response_model=dict)
def update_expense(expense_id: int, amount: float = None, category: str = None, date: str = None, db: Session = Depends(get_db)):
    manager = ExpenseManager(db)
    updated = manager.update_expense(expense_id, amount, category, date)
    if not updated:
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": "Expense updated", "expense": {"id": updated.id, "category": updated.category, "amount": updated.amount, "date": updated.date}}


@router.delete("/{expense_id}", response_model=dict)
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    manager = ExpenseManager(db)
    if not manager.delete_expense(expense_id):
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"message": f"Expense {expense_id} deleted successfully"}
