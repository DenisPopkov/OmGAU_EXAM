def replace_a_with_o(text):
    count = text.count("а")
    new_text = text.replace("а", "о")
    length = len(new_text)
    return new_text, count, length


if __name__ == "__main__":
    s = input()
    new_text, count, length = replace_a_with_o(s)
    print(new_text)
    print(count)
    print(length)
