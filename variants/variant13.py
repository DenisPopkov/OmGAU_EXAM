"""
Вариант 13
Дана строка символов, среди которых есть одна открывающаяся и одна закрывающаяся скобки. Вывести на экран все символы, расположенные внутри этих скобок.
"""

def inside_parentheses(text):
    start = text.find("(")
    end = text.find(")")
    if start != -1 and end != -1 and start < end:
        return text[start + 1:end]
    return ""


if __name__ == "__main__":
    s = input()
    print(inside_parentheses(s))
