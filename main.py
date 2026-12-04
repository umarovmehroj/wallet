import json

DATA_FILE = "data.json"

def load_expenses():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, ensure_ascii=False, indent=2)





def main():
    expenses = load_expenses()

    while True:
        print()
        print("1 - добавить расход")
        print("2 - показать все рассходы")
        print("0 - выход")

        choice = input("Выбери пункт: ")

        if choice == "0":
            print("Пока!")
            break
        elif choice == "1":
            amount =int(input("Сумма: " ))
            category = input("Категория: ")
            expenses.append({"amount": amount, "category": category})
            save_expenses(expenses)
            print("Записал!")
        elif choice == "2":
            if not expenses:
                print("Пока пусто")
            else:
                for expense in expenses:
                    print(f"{expense['category']} -{expense['amount']} руб.")
        else:
            print("Нет такого пункта")


if __name__ == '__main__':
    main()