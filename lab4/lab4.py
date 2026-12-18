"""Лабораторная работа № 4. Вариант № 3, средняя сложность."""

from functools import reduce
import random


def sum_numbers(numbers):
    """Вычислить сумму элементов списка с помощью reduce."""
    return reduce(lambda total, number: total + number, numbers, 0)


def fibonacci_generator(count):
    """Выдать заданное количество чисел Фибоначчи, начиная с 0."""
    first, second = 0, 1
    for _ in range(count):
        yield first
        first, second = second, first + second


def random_generator(lower, upper, count):
    """Выдать count случайных целых чисел от lower до upper включительно."""
    for _ in range(count):
        yield random.randint(lower, upper)


if __name__ == "__main__":
    print("Задание 1 (№ 3). Сумма чисел через reduce")
    numbers = [1, 2, 3, 4, 5]
    print("Исходный список:", numbers)
    print("Сумма:", sum_numbers(numbers))

    print("\nЗадание 2 (№ 5). Генератор Фибоначчи")
    print("Первые 10 чисел:", list(fibonacci_generator(10)))

    print("\nЗадание 3 (№ 9). Генератор случайных чисел в диапазоне")
    lower, upper = 1, 100
    print("Диапазон:", lower, "—", upper, "(включительно)")
    print("10 случайных чисел:", list(random_generator(lower, upper, 10)))
