# Personal Expense Tracker

A personal expense management system built with Python
and Clean Architecture.

## Author

Saraí Mariel Vega Ortega

## Features

- Define monthly budgets.
- Register personal expenses.
- List expenses by month and category.
- Generate monthly financial summaries.
- Display budget alerts.
- Support text and JSON output.
- Store data persistently using SQLite.

## Business Rules

- Expenses must be greater than zero.
- Maximum amount per expense: 800 BOB.
- Budget alert threshold: 75%.
- Future expense dates are not allowed.
- Categories: Alimentacion, Transporte, Educacion,
  Entretenimiento and Salud.

## Technologies

| Tool | Version |
|---|---|
| Python | 3.13.14 |
| pip | 26.1.2 |
| SQLite | 3.50.4 |
| Pytest | 9.2.0 |
| Ruff | 0.17.6 |
| Import Linter | 2.17 |
| Git | 2.54.0.windows.1 |
| VS Code | 1.149.0 |

## Installation

Clone the repository:

```bash
git clone https://github.com/Sarai013/personal-expense-tracker.git
cd personal-expense-tracker
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

## Run the Application

```bash
python -m src.infrastructure.main
```

The SQLite database is created automatically.
No environment variables or external services are required.

## Automated Tests

```bash
python -m pytest
```

## Code Quality

```bash
ruff check .
ruff format --check .
```

To format the code:

```bash
ruff format .
```

## Architecture Verification

```bash
lint-imports
```

## Project Structure

```text
src/
    domain/
    application/
    adapters/
    infrastructure/
tests/
docs/
.github/workflows/
```

## Architecture Diagram

```mermaid
flowchart TD
    I[Infrastructure] --> A[Adapters]
    I --> U[Application]
    A --> U
    U --> D[Domain]
```

Dependencies always point toward the inner layers.

- Domain: entities and business rules.
- Application: use cases, DTOs and repository interface.
- Adapters: memory repository and presenter.
- Infrastructure: SQLite, CLI and dependency composition.

## Continuous Integration

GitHub Actions automatically runs tests, linting,
formatting checks and architecture verification.

## References

- https://docs.python.org/3/
- https://docs.pytest.org/
- https://docs.astral.sh/ruff/
- https://import-linter.readthedocs.io/
- https://docs.github.com/en/actions
