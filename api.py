from fastapi import FastAPI
from pydantic import BaseModel

from main import calculate_totals, load_expenses, save_expenses

app = FastAPI(title="Wallet Api")


class ExpenseIn(BaseModel):
    amount: int
    category: str


@app.get("/expenses")
def list_expenses():
    return load_expenses()


@app.post("/expenses", status_code=201)
def add_expenses(expense: ExpenseIn):
    expenses = load_expenses()
    expenses.append(expense.model_dump())
    save_expenses(expenses)
    return expense


@app.get("/report")
def get_report():
    return calculate_totals(load_expenses())
