from fastapi import APIRouter
from .models import Expense, ExpenseCreate
from .storage import load_expenses, save_expenses
from typing import Optional
from fastapi import HTTPException
from fastapi import status

router = APIRouter()

@router.get("/expenses",response_model=list[Expense])
def get_expenses(category: Optional[str] = None):
    expenses = load_expenses()

    if category:
        filtered_expenses = []

        for expense in expenses:
            if expense["category"].lower() == category.lower():
                filtered_expenses.append(expense)

        return filtered_expenses

    return expenses

@router.get("/expenses/total")
def get_total_expenses(category: Optional[str] = None):
    expenses = load_expenses()

    total = 0

    for expense in expenses:
        if category is None or expense["category"].lower() == category.lower():
            total += expense["amount"]

    return {
        "category": category if category else "All",
        "total_expense": total
    }

@router.post("/expenses", status_code=status.HTTP_201_CREATED)
def add_expense(expense: ExpenseCreate):
    """
    Add a new expense to the tracker.
    """
    expenses = load_expenses()
    new_id = max([expense["id"] for expense in expenses], default=0) + 1
    new_expense = {
        "id": new_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": str(expense.date)
    }

    expenses.append(new_expense)

    save_expenses(expenses)

    return {
        "message": "Expense added successfully",
        "expense": new_expense
    }

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            return {
                "message": f"Expense with ID {expense_id} deleted successfully"
                }

    raise HTTPException(
    status_code=404,
    detail="Expense not found"
)