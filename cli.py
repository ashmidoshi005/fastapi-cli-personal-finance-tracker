import typer
from src.controllers.income_management import IncomeManager
from src.controllers.expense_management import ExpenseManager
from src.database.database import SessionLocal, init_db
from src.utils import charts

app = typer.Typer()
income_app = typer.Typer()
expense_app = typer.Typer()

income_manager = IncomeManager()
expense_manager = ExpenseManager()


@income_app.command("add")
def add_income(amount: float, source: str, date: str):
    """Add a new income"""
    income = income_manager.add_income(amount, source, date)
    typer.echo(f"Income added: {income.id} | {income.amount} | {income.source} | {income.date}")

@income_app.command("view")
def view_incomes():
    """View all incomes"""
    incomes = income_manager.view_incomes()
    if not incomes:
        typer.echo("No incomes found.")
        return
    for i in incomes:
        typer.echo(f"{i.id} | {i.amount} | {i.source} | {i.date}")

@income_app.command("edit")
def edit_income(income_id: int, amount: float = None, source: str = None, date: str = None):
    """Edit an existing income"""
    updated_income = income_manager.edit_income(income_id, amount, source, date)
    if updated_income:
        typer.echo(f"Updated: {updated_income.id} | {updated_income.amount} | {updated_income.source} | {updated_income.date}")
    else:
        typer.echo("Income not found!")

@income_app.command("delete")
def delete_income(income_id: int):
    """Delete an income"""
    deleted_income = income_manager.delete_income(income_id)
    if deleted_income:
        typer.echo(f"Deleted: {deleted_income.id} | {deleted_income.amount} | {deleted_income.source} | {deleted_income.date}")
    else:
        typer.echo("Income not found!")



@expense_app.command("add")
def add_expense(amount: float, category: str, date: str):
    """Add a new expense"""
    expense = expense_manager.add_expense(amount, category, date)
    typer.echo(f"Expense added: {expense.id} | {expense.amount} | {expense.category} | {expense.date}")

@expense_app.command("view")
def view_expenses():
    """View all expenses"""
    expenses = expense_manager.view_expenses()
    if not expenses:
        typer.echo("No expenses found.")
        return
    for e in expenses:
        typer.echo(f"{e.id} | {e.amount} | {e.category} | {e.date}")

@expense_app.command("edit")
def edit_expense(expense_id: int, amount: float = None, category: str = None, date: str = None):
    """Edit an existing expense"""
    updated_expense = expense_manager.edit_expense(expense_id, amount, category, date)
    if updated_expense:
        typer.echo(f"Updated: {updated_expense.id} | {updated_expense.amount} | {updated_expense.category} | {updated_expense.date}")
    else:
        typer.echo("Expense not found!")

@expense_app.command("delete")
def delete_expense(expense_id: int):
    """Delete an expense"""
    deleted_expense = expense_manager.delete_expense(expense_id)
    if deleted_expense:
        typer.echo(f"Deleted: {deleted_expense.id} | {deleted_expense.amount} | {deleted_expense.category} | {deleted_expense.date}")
    else:
        typer.echo("Expense not found!")


app.add_typer(income_app, name="income")
app.add_typer(expense_app, name="expense")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.command()
def income_chart():
    """Show income chart."""
    db = next(get_db())
    manager = IncomeManager(db)
    incomes = manager.view_income()
    charts.income_chart(incomes)  

@app.command()
def expense_chart():
    """Show expense chart."""
    db = next(get_db())
    manager = ExpenseManager(db)
    expenses = manager.view_expenses()
    charts.expense_chart(expenses)  

if __name__ == "__main__":
    init_db()
    app()
