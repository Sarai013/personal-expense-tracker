from datetime import date, timedelta
from decimal import Decimal

import pytest

from src.domain.entities import Budget, Expense, budget_status


def test_valid_expense():
    expense = Expense(Decimal("100"), "Salud", date.today(), "Medicine")
    assert expense.amount == Decimal("100")


@pytest.mark.parametrize("amount", ["0", "-10", "801"])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        Expense(Decimal(amount), "Salud", date.today(), "Test")


def test_invalid_category():
    with pytest.raises(ValueError):
        Expense(Decimal("100"), "Other", date.today(), "Test")


def test_future_date():
    with pytest.raises(ValueError):
        Expense(
            Decimal("100"),
            "Salud",
            date.today() + timedelta(days=1),
            "Test",
        )


def test_invalid_budget():
    with pytest.raises(ValueError):
        Budget("Salud", Decimal("0"))


@pytest.mark.parametrize(
    "total, expected",
    [
        ("500", "OK"),
        ("750", "CERCA DEL LÍMITE"),
        ("1000", "CERCA DEL LÍMITE"),
        ("1100", "EXCEDIDO"),
    ],
)
def test_budget_status(total, expected):
    assert budget_status(Decimal(total), Decimal("1000")) == expected


def test_without_budget():
    assert budget_status(Decimal("100"), None) == "SIN PRESUPUESTO"
