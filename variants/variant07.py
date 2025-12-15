def star_p_in_first_half(text):
    n = len(text)
    half = n // 2
    result = ""
    index = 0
    while index < n:
        if index < half and text[index] == "п":
            result += "*"
        else:
            result += text[index]
        index += 1
    return result


if __name__ == "__main__":
    s = input()
    print(star_p_in_first_half(s))
