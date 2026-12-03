def word_frequency(text: str) -> dict:
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
if __name__ == "__main__":
    sentence = "AI is the  future and python powers AI"
    print(word_frequency(sentence))
