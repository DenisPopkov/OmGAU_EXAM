def count_word_occurrences(text, word):
    words = text.split()
    count = 0
    for w in words:
        if w == word:
            count += 1
    return count


if __name__ == "__main__":
    text = input()
    word = input()
    print(count_word_occurrences(text, word))
