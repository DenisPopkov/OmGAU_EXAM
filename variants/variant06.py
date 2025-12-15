"""
Вариант 6
В строке удалить все буквы "а" и подсчитать количество удаленных символов.
"""

def remove_a(text):
    count = text.count("а")
    new_text = text.replace("а", "")
    return new_text, count


if __name__ == "__main__":
    s = input()
    result, removed_count = remove_a(s)
    print(result)
    print(removed_count)
