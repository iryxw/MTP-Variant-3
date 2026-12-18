"""Лабораторная № 1, задание № 3: добавление файла и коммит."""


def rectangle_area(width, height):
    return width * height


if __name__ == "__main__":
    width = 5
    height = 3
    print("Ширина:", width)
    print("Высота:", height)
    print("Площадь прямоугольника:", rectangle_area(width, height))
