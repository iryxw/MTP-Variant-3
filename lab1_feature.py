"""Лабораторная № 1, задание № 5: новый файл в ветке feature."""


def celsius_to_fahrenheit(temperature):
    return temperature * 9 / 5 + 32


if __name__ == "__main__":
    temperature = 20
    print("Температура в градусах Цельсия:", temperature)
    print("Температура в градусах Фаренгейта:",
          celsius_to_fahrenheit(temperature))
