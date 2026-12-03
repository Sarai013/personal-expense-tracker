from datetime import date
from decimal import Decimal

from src.adapters.memory_repository import MemoryRepository
from src.application.dto import BudgetDTO, ExpenseDTO
from src.application.use_cases import ExpenseService
from src.infrastructure.sqlite_repository import SQLiteRepository


def test_budget_and_alerts():
    service = ExpenseService(MemoryRepository())
    service.define_budget(BudgetDTO("Salud", Decimal("1000")))

    def register(amount):
        return service.register_expense(
            ExpenseDTO(Decimal(amount), "Salud", date.today(), "Test")
        )

    assert register("500") is None
    assert register("250") == "CERCA DEL LÍMITE"
    assert register("300") == "EXCEDIDO"

    month = date.today().strftime("%Y-%m")
    assert len(service.list_expenses(month, "Salud")) == 3

    summary = service.monthly_summary(month)
    health = next(s for s in summary if s.category == "Salud")
    assert health.spent == Decimal("1050")
    assert health.remaining == Decimal("-50")
    assert health.status == "EXCEDIDO"


def test_sqlite_persistence(tmp_path):
    path = tmp_path / "test.db"
    service = ExpenseService(SQLiteRepository(path))

    service.define_budget(BudgetDTO("Salud", Decimal("500")))
    service.register_expense(
        ExpenseDTO(Decimal("100"), "Salud", date.today(), "Medicine")
    )

    reopened = ExpenseService(SQLiteRepository(path))
    month = date.today().strftime("%Y-%m")
    expenses = reopened.list_expenses(month)

    assert len(expenses) == 1
    assert expenses[0].amount == Decimal("100")

    summary = reopened.monthly_summary(month)
    health = next(s for s in summary if s.category == "Salud")
    assert health.budget == Decimal("500")
    assert health.remaining == Decimal("400")
