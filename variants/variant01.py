"""
Вариант 1
Дана строка, содержащая русскоязычный текст. Найти количество слов, начинающихся с буквы "е".
"""

def count_words_starting_with_e(text):
    words = text.split()
    result = 0
    for w in words:
        if w.lower().startswith("е"):
            result += 1
    return result


if __name__ == "__main__":
    s = input()
    print(count_words_starting_with_e(s))
