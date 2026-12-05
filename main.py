import json
import os

DATA_FILE = "data.json"


def load_expenses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.decoder.JSONDecodeError):
        return []


def save_expenses(expenses):
    temp_file = DATA_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(expenses, file, ensure_ascii=False, indent=2)
    os.replace(temp_file, DATA_FILE)


def ask_amount():
    while True:
        try:
            amount = int(input("Сумма: "))
        except ValueError:
            print("Нужно число цифрами. Например: 250")
            continue
        if amount <= 0:
            print("Сумма должна быть больше нуля.")
            continue
        return amount


def ask_text(prompt):
    while True:
        text = input(prompt).strip()
        if not text:
            print("Пустое значение не подойдёт.")
            continue
        try:
            text.encode("utf-8")
        except UnicodeEncodeError:
            print("Символы введены некоректно. Попробуй набрать заново.")
            continue
        return text


def calculate_totals(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


def remove_by_index(expenses, index):
    return expenses[:index] + expenses[index + 1:]


def show_report(expenses):
    if not expenses:
        print("Пока пусто")
        return

    totals = calculate_totals(expenses)
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print()
    for category, total in sorted(totals.items()):
        print(f"{category}: {total} руб.")
    print(f"Всего: {sum(totals.values())} руб.")


def show_expenses(expenses):
    if not expenses:
        print("Пока пусто")
        return

    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['category']} - {expense['amount']} руб.")


def delete_expenses(expenses):
    if not expenses:
        print("Пока пусто")
        return

    show_expenses(expenses)

    try:
        number = int(input("Номер расхода для удаления: "))
    except ValueError:
        print("Нужно число.")
        return

    if not 1 <= number <= len(expenses):
        print("Нет такого номера.")
        return

    index = number - 1
    removed = expenses[index]
    expenses[:] = remove_by_index(expenses, index)
    save_expenses(expenses)
    print(f"Удалено: {removed['category']} - {removed['amount']} руб.")



def main():
    expenses = load_expenses()

    while True:
        print()
        print("1 - добавить расход")
        print("2 - показать все рассходы")
        print("3 - отчёт по категориям")
        print("4 - удалить расход")
        print("0 - выход")

        choice = input("Выбери пункт: ")

        if choice == "0":
            print("Пока!")
            break
        elif choice == "1":
            amount = ask_amount()
            category = ask_text("Категория: ")
            expenses.append({"amount": amount, "category": category})
            save_expenses(expenses)
            print("Записал!")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_report(expenses)
        elif choice == "4":
            delete_expenses(expenses)
        else:
            print("Нет такого пункта")


if __name__ == '__main__':
    main()