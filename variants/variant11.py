"""
Вариант 11
Дана строка. Подсчитать самую длинную последовательность подряд идущих букв «н». Преобразовать ее, заменив точками все восклицательные знаки.
"""

def longest_n_and_replace_exclamations(text):
    max_count = 0
    current = 0
    for ch in text:
        if ch == "н":
            current += 1
            if current > max_count:
                max_count = current
        else:
            current = 0
    new_text = text.replace("!", ".")
    return max_count, new_text


if __name__ == "__main__":
    s = input()
    max_n, result = longest_n_and_replace_exclamations(s)
    print(max_n)
    print(result)
