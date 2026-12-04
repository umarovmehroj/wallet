def main():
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
            print("Тут скоро будет добавление")
        elif choice == "2":
            print("Тут скоро будет сисок")
        else:
            print("Нет такого пункта")


if __name__ == '__main__':
    main()