from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from src.application.dto import BudgetDTO, ExpenseDTO
from src.domain.entities import (
    ALERT_THRESHOLD,
    CATEGORIES,
    MAX_EXPENSE,
)


def read_month():
    month = input("Mes (AAAA-MM): ").strip()
    parsed = datetime.strptime(month, "%Y-%m")
    if parsed.strftime("%Y-%m") != month:
        raise ValueError("Utilice el formato AAAA-MM.")
    return month


def run_menu(service, presenter):
    print("=" * 50)
    print("SISTEMA DE CONTROL DE GASTOS PERSONALES")
    print("Autora: Saraí Mariel Vega Ortega")
    print(f"Umbral de alerta: {ALERT_THRESHOLD:.0%}")
    print(f"Monto maximo por gasto: {MAX_EXPENSE} Bs")
    print("=" * 50)

    while True:
        print("\n1. Definir presupuesto")
        print("2. Registrar gasto")
        print("3. Listar gastos")
        print("4. Resumen mensual")
        print("5. Cambiar formato de salida")
        print("0. Salir")

        option = input("Seleccione una opcion: ").strip()

        try:
            if option == "1":
                print("Categorias:", ", ".join(CATEGORIES))
                category = input("Categoria: ").strip()
                amount = Decimal(input("Presupuesto (Bs): "))
                result = service.define_budget(BudgetDTO(category, amount))
                presenter.show(result)
                print("Presupuesto guardado correctamente.")

            elif option == "2":
                print("Categorias:", ", ".join(CATEGORIES))
                category = input("Categoria: ").strip()
                amount = Decimal(input("Monto (Bs): "))
                day = date.fromisoformat(input("Fecha (AAAA-MM-DD): "))
                description = input("Descripcion: ")
                alert = service.register_expense(
                    ExpenseDTO(amount, category, day, description)
                )
                presenter.show(
                    {
                        "message": "Gasto registrado correctamente.",
                        "alert": alert,
                    }
                )

            elif option == "3":
                month = read_month()
                category = input("Categoria (Enter para todas): ").strip()
                presenter.show(service.list_expenses(month, category or None))

            elif option == "4":
                presenter.show(service.monthly_summary(read_month()))

            elif option == "5":
                output = input("Formato (text/json): ").strip()
                if output not in ("text", "json"):
                    raise ValueError("Formato no valido.")
                presenter.output_format = output
                print(f"Formato seleccionado: {output}")

            elif option == "0":
                print("Hasta pronto.")
                break

            else:
                print("Opcion no valida.")

        except InvalidOperation:
            print("Error: Introduzca un monto numerico valido.")
        except ValueError as error:
            print(f"Error: {error}")
