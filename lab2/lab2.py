"""Лабораторная работа № 2. Вариант № 3, средняя сложность."""


def factorial(number):
    """Вычислить факториал неотрицательного целого числа."""
    if number < 0:
        raise ValueError("Число должно быть неотрицательным")
    result = 1
    for factor in range(1, number + 1):
        result *= factor
    return result


def prime_numbers():
    """Создать список простых чисел от 2 до 100."""
    primes = []
    for number in range(2, 101):
        is_prime = True
        for divisor in range(2, number):
            if number % divisor == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(number)
    return primes


def minimum(numbers):
    """Найти минимальный элемент непустого списка."""
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    result = numbers[0]
    for number in numbers:
        if number < result:
            result = number
    return result


if __name__ == "__main__":
    print("Задание 1 (№ 3). Факториал числа")
    print("0! =", factorial(0))
    print("5! =", factorial(5))

    print("\nЗадание 2 (№ 5). Список простых чисел до 100")
    print(prime_numbers())

    print("\nЗадание 3 (№ 9). Минимальный элемент списка")
    numbers = [8, 3, -5, 12, 0]
    print("Список:", numbers)
    print("Минимальный элемент:", minimum(numbers))
