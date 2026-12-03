from src.domain.entities import Budget, Expense


class MemoryRepository:
    def __init__(self):
        self.budgets: dict[str, Budget] = {}
        self.expenses: list[Expense] = []

    def save_budget(self, budget: Budget) -> None:
        self.budgets[budget.category] = budget

    def get_budget(self, category: str) -> Budget | None:
        return self.budgets.get(category)

    def add_expense(self, expense: Expense) -> None:
        self.expenses.append(expense)

    def list_expenses(self, month: str) -> list[Expense]:
        return [
            expense
            for expense in self.expenses
            if expense.date.strftime("%Y-%m") == month
        ]
