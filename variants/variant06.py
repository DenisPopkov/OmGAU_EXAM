def remove_a(text):
    count = text.count("а")
    new_text = text.replace("а", "")
    return new_text, count


if __name__ == "__main__":
    s = input()
    new_text, count = remove_a(s)
    print(new_text)
    print(count)
