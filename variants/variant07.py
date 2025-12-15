"""
Вариант 7
Дана строка. Преобразовать ее, заменив звездочками все буквы "п", встречающиеся среди первых n/2 символов. Здесь n - длина строки.
"""

text = input("Введите строку: ")
half = len(text) // 2

first_part = text[:half].replace("п", "*")
second_part = text[half:]

result = first_part + second_part
print("Результат преобразования:", result)
