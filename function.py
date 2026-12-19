def average(numbers):
    # Вычисление среднего арифметического списка чисел
    if not numbers:
        raise ValueError("Список чисел не должен быть пустым")

    return sum(numbers) / len(numbers)
