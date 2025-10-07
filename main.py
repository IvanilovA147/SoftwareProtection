import os


main_file = "main_file.txt"
alt_file = "alt_file.dat"


def write_main_file():
    data = input("Введіть дані для запису в основний файл: ")
    with open(main_file, "w", encoding="utf-8") as f:
        f.write(data)
    print("Дані записано в основний файл.")


def read_main_file():
    if os.path.exists(main_file):
        with open(main_file, "r", encoding="utf-8") as f:
            data = f.read()
        print("Дані з основного файлу:")
        print(data)
    else:
        print("Основний файл не існує.")


def write_alt_file():
    data = input("Введіть дані для запису в альтернативний потік: ")
    with open(alt_file, "wb") as f:
        f.write(data.encode("utf-8"))
    print("Дані записано в альтернативний файл (потік).")


def read_alt_file():
    if os.path.exists(alt_file):
        with open(alt_file, "rb") as f:
            data = f.read().decode("utf-8")
        print("Дані з альтернативного файлу (потоку):")
        print(data)
    else:
        print("Альтернативний файл не існує.")


def main():
    while True:
        print("\nМеню:")
        print("1 - Записати в основний файл")
        print("2 - Прочитати з основного файлу")
        print("3 - Записати в альтернативний потік")
        print("4 - Прочитати з альтернативного потоку")
        print("0 - Вийти")

        choice = input("Ваш вибір: ")

        if choice == "1":
            write_main_file()
        elif choice == "2":
            read_main_file()
        elif choice == "3":
            write_alt_file()
        elif choice == "4":
            read_alt_file()
        elif choice == "0":
            print("Вихід з програми.")
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    main()
