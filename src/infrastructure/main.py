from src.adapters.presenter import Presenter
from src.application.use_cases import ExpenseService
from src.infrastructure.cli import run_menu
from src.infrastructure.sqlite_repository import SQLiteRepository


def main():
    repository = SQLiteRepository()
    service = ExpenseService(repository)
    presenter = Presenter()
    run_menu(service, presenter)


if __name__ == "__main__":
    main()
