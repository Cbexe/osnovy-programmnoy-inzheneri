import re


def shorten_text(text):
    # Сначала удаляем пары скобок, внутри которых нет других скобок.
    while True:
        shorter, removed = re.subn(r"\([^()]*\)", "", text)
        if removed == 0:
            break
        text = shorter

    text = " ".join(text.split())
    return re.sub(r" +([.,!?;:])", r"\1", text)


if __name__ == "__main__":
    original = input("Исходный текст: ")
    print("Укороченный текст:", shorten_text(original))
