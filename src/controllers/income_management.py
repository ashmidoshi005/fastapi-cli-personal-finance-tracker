from src.database.models import Income
from src.database.database import SessionLocal
from datetime import datetime

class IncomeManager:
    def __init__(self):
        self.db = SessionLocal()

    def add_income(self, amount: float, source: str, date: str):
        income = Income(
            amount=amount,
            source=source,
            date=datetime.strptime(date, "%Y-%m-%d").date()
        )
        self.db.add(income)
        self.db.commit()
        self.db.refresh(income)
        return income

    def view_incomes(self):
        return self.db.query(Income).all()

    def edit_income(self, income_id: int, amount: float = None, source: str = None, date: str = None):
        income = self.db.query(Income).filter(Income.id == income_id).first()
        if not income:
            return None
        if amount:
            income.amount = amount
        if source:
            income.source = source
        if date:
            income.date = datetime.strptime(date, "%Y-%m-%d").date()
        self.db.commit()
        return income

    def delete_income(self, income_id: int):
        income = self.db.query(Income).filter(Income.id == income_id).first()
        if not income:
            return None
        self.db.delete(income)
        self.db.commit()
        return income
