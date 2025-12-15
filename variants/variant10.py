def capitalize_each_word(text):
    words = text.split()
    result = []
    for w in words:
        result.append(w.capitalize())
    return " ".join(result)


if __name__ == "__main__":
    s = input()
    print(capitalize_each_word(s))
