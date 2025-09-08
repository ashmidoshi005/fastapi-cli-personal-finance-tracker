from src.database.models import Expense
from src.database.database import SessionLocal
from datetime import datetime

class ExpenseManager:
    def __init__(self):
        self.db = SessionLocal()

    def add_expense(self, amount: float, category: str, date: str):
        expense = Expense(
            amount=amount,
            category=category,
            date=datetime.strptime(date, "%Y-%m-%d").date()
        )
        self.db.add(expense)
        self.db.commit()
        self.db.refresh(expense)
        return expense

    def view_expenses(self):
        return self.db.query(Expense).all()

    def edit_expense(self, expense_id: int, amount: float = None, category: str = None, date: str = None):
        expense = self.db.query(Expense).filter(Expense.id == expense_id).first()
        if not expense:
            return None
        if amount:
            expense.amount = amount
        if category:
            expense.category = category
        if date:
            expense.date = datetime.strptime(date, "%Y-%m-%d").date()
        self.db.commit()
        return expense

    def delete_expense(self, expense_id: int):
        expense = self.db.query(Expense).filter(Expense.id == expense_id).first()
        if not expense:
            return None
        self.db.delete(expense)
        self.db.commit()
        return expense
