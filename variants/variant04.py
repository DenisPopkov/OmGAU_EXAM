"""
Вариант 4
В строке заменить букву(а) буквой (о). Подсчитать количество замен. Подсчитать, сколько символов в строке.
"""

def replace_a_with_o(text):
    count = text.count("а")
    new_text = text.replace("а", "о")
    length = len(new_text)
    return new_text, count, length


if __name__ == "__main__":
    s = input()
    result, replacements, length = replace_a_with_o(s)
    print(result)
    print(replacements)
    print(length)
