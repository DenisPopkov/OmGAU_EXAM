def inside_parentheses(text):
    start = text.find("(")
    end = text.find(")")
    if start != -1 and end != -1 and start < end:
        return text[start + 1:end]
    return ""


if __name__ == "__main__":
    s = input()
    print(inside_parentheses(s))
