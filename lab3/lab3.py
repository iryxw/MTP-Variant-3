"""Лабораторная работа № 3. Вариант № 3, средняя сложность."""

from pathlib import Path
from tempfile import NamedTemporaryFile


class BankAccount:
    """Банковский счёт с пополнением и снятием средств."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств на счёте")
        self.balance -= amount

    def show_balance(self):
        print("Текущий баланс:", self.balance)


class Animal:
    """Базовый класс животного."""

    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Меня зовут {self.name}"

    def speak(self):
        return f"{self.name} издаёт звук"


class Dog(Animal):
    """Собака наследует имя и метод знакомства у животного."""

    def speak(self):
        return f"{self.name} говорит: Гав!"


class TextFile:
    """Чтение и запись текстового файла в кодировке UTF-8."""

    def __init__(self, filename):
        self.filename = filename

    def write(self, text):
        with open(self.filename, "w", encoding="utf-8") as file:
            file.write(text)

    def read(self):
        with open(self.filename, "r", encoding="utf-8") as file:
            return file.read()


if __name__ == "__main__":
    print("Задание 1 (№ 3). Банковский счёт")
    account = BankAccount()
    account.show_balance()
    account.deposit(1000)
    print("Пополнение: 1000")
    account.show_balance()
    account.withdraw(300)
    print("Снятие: 300")
    account.show_balance()

    print("\nЗадание 2 (№ 5). Наследование: Животное → Собака")
    animal = Animal("Животное")
    print(animal.speak())
    dog = Dog("Шарик")
    print(dog.introduce())
    print(dog.speak())

    print("\nЗадание 3 (№ 9). Работа с текстовым файлом")
    with NamedTemporaryFile(
        dir=Path(__file__).parent, suffix=".txt", delete_on_close=False
    ) as temporary_file:
        temporary_file.close()
        text_file = TextFile(temporary_file.name)
        text = "Пример записи и чтения текстового файла."
        text_file.write(text)
        print("Записано:", text)
        print("Прочитано:", text_file.read())
