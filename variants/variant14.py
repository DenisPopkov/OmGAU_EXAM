"""
Вариант 14
Дана строка. Вывести все слова, начинающиеся на букву "а" и слова оканчивающиеся на букву "я".
"""

def words_starting_a_or_ending_ya(text):
    words = text.split()
    result = []
    for w in words:
        if w.startswith("а") or w.endswith("я"):
            result.append(w)
    return result


if __name__ == "__main__":
    s = input()
    for word in words_starting_a_or_ending_ya(s):
        print(word)
