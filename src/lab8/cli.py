import argparse

from lab8.function import average


def main():
    # Создание обработчика аргументов командной строки
    parser = argparse.ArgumentParser(
        description="Вычисление среднего арифметического"
    )

    # Описание входных аргументов
    parser.add_argument(
        "numbers",
        type=float,
        nargs="+",
        help="Список чисел для вычисления среднего"
    )

    # Получение аргументов командной строки
    args = parser.parse_args()

    # Вычисление и вывод результата
    result = average(args.numbers)
    print(f"Среднее арифметическое: {result}")


if __name__ == "__main__":
    main()
