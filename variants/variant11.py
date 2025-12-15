"""
Вариант 11
Дана строка. Подсчитать самую длинную последовательность подряд идущих букв «н».
Преобразовать ее, заменив точками все восклицательные знаки.
"""


text = input("Введите строку: ")
max_sequence_length = 0
current_sequence_length = 0

for char in text:
    if char == "н":
        current_sequence_length += 1
        if current_sequence_length > max_sequence_length:
            max_sequence_length = current_sequence_length
    else:
        current_sequence_length = 0

new_text = text.replace("!", ".")

print("Самая длинная последовательность букв 'н':", max_sequence_length)
print("Строка после замены '!' на '.':", new_text)
