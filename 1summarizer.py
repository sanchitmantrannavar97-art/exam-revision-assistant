import string
import sys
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
def generate_questions(keywords):
    questions = []

    for word, _ in keywords[:5]:
        questions.append(f"What is {word}?")
        questions.append(f"Explain {word}.")

    return questions

def main():
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <filename>")
        return

    filename = sys.argv[1]

    text = read_file(filename)
    text = clean_text(text)
    keywords = extract_keywords(text)

    print("Important Keywords:\n")
    for word, count in keywords[:5]:
        print(word, "-", count)

    questions = generate_questions(keywords)

    print("\nGenerated Questions:\n")
    for q in questions:
        print("-", q)
if __name__=="__main__":
    main()

    