def make_abbreviation(text):
    letters = []
    for word in text.split():
        if len(word) >= 3:
            letters.append(word[0].upper())
    return "".join(letters)


if __name__ == "__main__":
    print(make_abbreviation(input()))
