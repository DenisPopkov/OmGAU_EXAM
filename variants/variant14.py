"""
Вариант 14
Дана строка. Вывести все слова, начинающиеся на букву "а" и слова оканчивающиеся на букву "я".
"""

text = input("Введите строку: ")
words = text.split()

print("Слова, начинающиеся на 'а' или оканчивающиеся на 'я':")
for word in words:
    if word.startswith("а") or word.endswith("я"):
        print(word)
