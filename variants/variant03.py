"""
Вариант 3
В строке удалить символ точку (.) и подсчитать количество удаленных символов.
"""

def remove_dots(text):
    count = text.count(".")
    new_text = text.replace(".", "")
    return new_text, count


if __name__ == "__main__":
    s = input()
    result, removed_count = remove_dots(s)
    print(result)
    print(removed_count)
