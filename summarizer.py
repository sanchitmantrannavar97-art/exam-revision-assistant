# Read the notes file
with open("notes.txt", "r") as file:
    text = file.read().lower()

# Split text into sentences
sentences = text.split(".")

# Take first 2 sentences as summary
summary = sentences[:2]

print("Summary:\n")

for sentence in summary:
    print(sentence.strip())