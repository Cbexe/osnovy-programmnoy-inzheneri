import re


def split_sentences(text):
    parts = re.findall(r"[^.!?]+[.!?]+", text)
    return [" ".join(part.split()) for part in parts if part.rstrip(".!?").strip()]


if __name__ == "__main__":
    text = input()
    sentences = split_sentences(text)
    for sentence in sentences:
        print(sentence)
    print(f"Предложений в тексте: {len(sentences)}")
