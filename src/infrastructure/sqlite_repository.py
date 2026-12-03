import sqlite3
from contextlib import closing
from datetime import date
from decimal import Decimal
from pathlib import Path

from src.domain.entities import Budget, Expense


class SQLiteRepository:
    def __init__(self, path: str | Path = "expenses.db"):
        self.path = path
        with closing(sqlite3.connect(self.path)) as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS budgets (
                    category TEXT PRIMARY KEY,
                    amount TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    amount TEXT NOT NULL,
                    category TEXT NOT NULL,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL
                );
            """)
            conn.commit()

    def save_budget(self, budget: Budget) -> None:
        with closing(sqlite3.connect(self.path)) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO budgets VALUES (?, ?)",
                (budget.category, str(budget.amount)),
            )
            conn.commit()

    def get_budget(self, category: str) -> Budget | None:
        with closing(sqlite3.connect(self.path)) as conn:
            row = conn.execute(
                "SELECT category, amount FROM budgets WHERE category = ?",
                (category,),
            ).fetchone()

        return Budget(row[0], Decimal(row[1])) if row else None

    def add_expense(self, expense: Expense) -> None:
        with closing(sqlite3.connect(self.path)) as conn:
            conn.execute(
                """INSERT INTO expenses
                (amount, category, date, description)
                VALUES (?, ?, ?, ?)""",
                (
                    str(expense.amount),
                    expense.category,
                    expense.date.isoformat(),
                    expense.description,
                ),
            )
            conn.commit()

    def list_expenses(self, month: str) -> list[Expense]:
        with closing(sqlite3.connect(self.path)) as conn:
            rows = conn.execute(
                """SELECT amount, category, date, description
                FROM expenses WHERE substr(date, 1, 7) = ?
                ORDER BY date, id""",
                (month,),
            ).fetchall()

        return [
            Expense(Decimal(a), c, date.fromisoformat(d), desc)
            for a, c, d, desc in rows
        ]
