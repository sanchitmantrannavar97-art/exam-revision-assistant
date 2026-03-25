import string

def read_file(filename):
    with open(filename, "r") as file:
        return file.read().lower()

def clean_text(text):
    for p in string.punctuation:
        text = text.replace(p, "")
    return text

def extract_keywords(text):
    stop_words = ["the", "is", "a", "of", "and", "to", "in", "that", "with", "as"]
    words = text.split()
    word_count = {}

    for word in words:
        if word not in stop_words:
            word_count[word] = word_count.get(word, 0) + 1

    return sorted(word_count.items(), key=lambda x: x[1], reverse=True)

def main():
    text = read_file("notes.txt")
    text = clean_text(text)
    keywords = extract_keywords(text)

    print("Important Keywords:\n")
    for word, count in keywords[:5]:
        print(word, "-", count)

if __name__ == "__main__":
    main()