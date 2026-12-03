from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass(frozen=True)
class ExpenseDTO:
    amount: Decimal
    category: str
    date: date
    description: str


@dataclass(frozen=True)
class BudgetDTO:
    category: str
    amount: Decimal


@dataclass(frozen=True)
class SummaryDTO:
    category: str
    spent: Decimal
    budget: Decimal | None
    remaining: Decimal | None
    status: str
