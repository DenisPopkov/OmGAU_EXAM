"""
Вариант 12
Дана строка. Вывести все слова, оканчивающиеся на букву "я".
"""

def words_ending_with_ya(text):
    words = text.split()
    result = []
    for w in words:
        if w.endswith("я"):
            result.append(w)
    return result


if __name__ == "__main__":
    s = input()
    for word in words_ending_with_ya(s):
        print(word)
