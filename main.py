print ("Калькулятор питон")
def add(first, second):
    return first + second


def subtract(first, second):
    return first - second


def multiply(first, second):
    return first * second


def divide(first, second):
    if second == 0:
        raise ValueError("Делить на ноль нельзя.")
    return first / second


def average(numbers):
    if not numbers:
        raise ValueError("Введите хотя бы одно число.")
    return sum(numbers) / len(numbers)


def main():
    print("Справка: выберите номер операции и введите числа по запросу. Для выхода введите 0.")
    operations = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide,
}

    while True:
        print("\n1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Деление")
        print("5. Среднее арифметическое")
        print("0. Выход")

        choice = input("Введитне номер пункта меню:").strip()

        if choice == "0":
            print("Работа завершена.")
            break

        if choice not in operations and choice != "5":
            print("Такого нет. Введите от 1 до 5 или 0 для прекращения.")
            continue

        try:
            if choice == "5":
                values = input("Введите числа через пробел: ").split()
                numbers = [float(value) for value in values]
                result = average(numbers)
            else:
                first = float(input("Введите первое число: "))
                second = float(input("Введите второе число: "))
                result = operations[choice](first, second)
        except ValueError as error:
            print(f"Ошибка: {error}")
        else:
            print(f"Результат: {result}")


if __name__ == "__main__":
    main()