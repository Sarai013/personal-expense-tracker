from decimal import Decimal

from src.application.dto import BudgetDTO, ExpenseDTO, SummaryDTO
from src.application.repository import ExpenseRepository
from src.domain.entities import (
    CATEGORIES,
    Budget,
    Expense,
    budget_status,
    validate_category,
)


class ExpenseService:
    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def define_budget(self, data: BudgetDTO) -> BudgetDTO:
        budget = Budget(data.category, data.amount)
        self.repository.save_budget(budget)
        return data

    def register_expense(self, data: ExpenseDTO) -> str | None:
        expense = Expense(
            data.amount,
            data.category,
            data.date,
            data.description,
        )
        self.repository.add_expense(expense)
        month = expense.date.strftime("%Y-%m")
        budget = self.repository.get_budget(expense.category)
        total = sum(
            (
                e.amount
                for e in self.repository.list_expenses(month)
                if e.category == expense.category
            ),
            Decimal("0"),
        )
        status = budget_status(total, budget.amount if budget else None)
        if status in ("OK", "SIN PRESUPUESTO"):
            return None
        return status

    def list_expenses(
        self, month: str, category: str | None = None
    ) -> list[ExpenseDTO]:
        if category is not None:
            validate_category(category)
        return [
            ExpenseDTO(e.amount, e.category, e.date, e.description)
            for e in self.repository.list_expenses(month)
            if category is None or e.category == category
        ]

    def monthly_summary(self, month: str) -> list[SummaryDTO]:
        expenses = self.repository.list_expenses(month)
        result = []
        for category in CATEGORIES:
            budget = self.repository.get_budget(category)
            total = sum(
                (e.amount for e in expenses if e.category == category),
                Decimal("0"),
            )
            amount = budget.amount if budget else None
            result.append(
                SummaryDTO(
                    category,
                    total,
                    amount,
                    amount - total if amount is not None else None,
                    budget_status(total, amount),
                )
            )
        return result
