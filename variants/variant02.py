def replace_colons_with_percent(text):
    count = text.count(":")
    new_text = text.replace(":", "%")
    return new_text, count


if __name__ == "__main__":
    s = input()
    new_text, count = replace_colons_with_percent(s)
    print(new_text)
    print(count)
