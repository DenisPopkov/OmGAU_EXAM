"""
Вариант 15
Дана строка текста. Подсчитать количество букв «т» в строке.
"""

def count_t(text):
    return text.count("т")


if __name__ == "__main__":
    s = input()
    print(count_t(s))
