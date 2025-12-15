"""
Вариант 2
В строке заменить все двоеточия (:) знаком процента (%). Подсчитать количество замен.
"""

def replace_colons_with_percent(text):
    count = text.count(":")
    new_text = text.replace(":", "%")
    return new_text, count


if __name__ == "__main__":
    s = input()
    result, replacements = replace_colons_with_percent(s)
    print(result)
    print(replacements)
