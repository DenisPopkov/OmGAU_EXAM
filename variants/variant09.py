"""
Вариант 9
Определить, сколько раз в тексте встречается заданное слово.
"""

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
    occurrences = count_word_occurrences(text, word)
    print(occurrences)
