"""
Вариант 8
Дана строка, заканчивающаяся точкой. Подсчитать, сколько слов в строке.
"""

def count_words_before_dot(text):
    if text.endswith("."):
        text = text[:-1]
    words = text.split()
    return len(words)


if __name__ == "__main__":
    s = input()
    print(count_words_before_dot(s))
