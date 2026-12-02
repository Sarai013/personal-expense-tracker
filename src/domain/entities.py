from dataclasses import dataclass
from datetime import date
from decimal import Decimal

ALERT_THRESHOLD = Decimal("0.75")
MAX_EXPENSE = Decimal("800")

CATEGORIES = (
    "Alimentacion",
    "Transporte",
    "Educacion",
    "Entretenimiento",
    "Salud",
)


def validate_category(category: str) -> None:
    if category not in CATEGORIES:
        raise ValueError("Categoria inexistente.")


@dataclass(frozen=True)
class Expense:
    amount: Decimal
    category: str
    date: date
    description: str

    def __post_init__(self):
        if not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("El monto debe ser mayor que cero.")
        if self.amount > MAX_EXPENSE:
            raise ValueError("El gasto supera el monto maximo permitido.")
        validate_category(self.category)
        if self.date > date.today():
            raise ValueError("La fecha no puede ser futura.")


@dataclass(frozen=True)
class Budget:
    category: str
    amount: Decimal

    def __post_init__(self):
        validate_category(self.category)
        if not self.amount.is_finite() or self.amount <= 0:
            raise ValueError("El presupuesto debe ser mayor que cero.")


def budget_status(total: Decimal, budget: Decimal | None) -> str:
    if budget is None:
        return "SIN PRESUPUESTO"
    if total > budget:
        return "EXCEDIDO"
    if total >= budget * ALERT_THRESHOLD:
        return "CERCA DEL LÍMITE"
    return "OK"
