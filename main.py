from container import Container
from core.currency_multiton import Currency


def menu():
    print("\n--- СИСТЕМА УПРАВЛІННЯ БАНКОМ ---")
    print("1. Створити нового клієнта")
    print("2. Поповнити баланс (готівкою)")
    print("3. Взяти КРЕДИТ (гроші додаються на баланс)")
    print("4. Відкрити ДЕПОЗИТ (гроші знімаються з балансу)")
    print("5. Конвертувати валюту (Калькулятор)")
    print("6. Показати інформацію про всіх клієнтів")
    print("0. Вийти")
    print("-" * 35)


def main():
    app = Container().build()

    Currency("USD", 38.5)
    Currency("EUR", 41.2)

    while True:
        menu()
        choice = input("Ваш вибір: ")

        try:
            if choice == "1":
                name = input("Введіть ім'я клієнта: ")
                app.create_account(name)
                print(f"Акаунт для {name} успішно створено.")

            elif choice == "2":
                name = input("Ім'я клієнта: ")
                amount = float(input("Сума поповнення: "))
                app.deposit(name, amount)
                print(f"Баланс поповнено на {amount}.")

            elif choice == "3":
                name = input("Ім'я клієнта: ")
                amount = float(input("Бажана сума кредиту: "))
                app.take_credit(name, amount)

            elif choice == "4":
                name = input("Ім'я клієнта: ")
                amount = float(input("Сума депозиту: "))
                app.open_deposit(name, amount)

            elif choice == "5":
                amount = float(input("Сума у валюті: "))
                code = input("Код валюти (USD / EUR): ").strip().upper()
                result = app.convert(amount, code)
                print(f"Результат після комісії банку: {result:.2f} UAH")

            elif choice == "6":
                print("\n--- Список клієнтів ---")
                if not app.bank.accounts:
                    print("База даних порожня.")
                else:
                    for name, acc in app.bank.accounts.items():
                        print(acc)

                        if acc.products:
                            for p in acc.products:
                                print(f"   - {p}")

            elif choice == "0":
                print("До побачення!")
                break

            else:
                print("Невірний вибір, спробуйте ще раз.")

        except ValueError as e:
            print(f"Помилка даних: {e}")
        except KeyError as e:
            print(f"Помилка пошуку: {e}")
        except Exception as e:
            print(f"Непередбачена помилка: {e}")


if __name__ == "__main__":
    main()