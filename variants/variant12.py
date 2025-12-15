"""
Вариант 12
Дана строка. Вывести все слова, оканчивающиеся на букву "я".
"""

text = input("Введите строку: ")

words = text.split()

print("Слова, оканчивающиеся на 'я':")
for word in words:
    if word.endswith("я"):
        print(word)
