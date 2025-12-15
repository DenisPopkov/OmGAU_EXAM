def remove_dots(text):
    count = text.count(".")
    new_text = text.replace(".", "")
    return new_text, count


if __name__ == "__main__":
    s = input()
    new_text, count = remove_dots(s)
    print(new_text)
    print(count)
