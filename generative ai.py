import random

# Sample text dataset (you can expand this)
text_corpus = """
Once upon a time, there was a small village. The villagers were kind and helpful.
One day, a mysterious stranger came to the village. Everyone was curious about the stranger.
The stranger shared magical stories that amazed the villagers. From that day, the village became famous for its tales.
"""

# 1. Build word-pairs dictionary
words = text_corpus.split()
word_dict = {}

for i in range(len(words)-1):
    key = words[i]
    next_word = words[i+1]
    if key in word_dict:
        word_dict[key].append(next_word)
    else:
        word_dict[key] = [next_word]

# 2. Generate new text
def generate_text(start_word, length=50):
    current_word = start_word
    output = [current_word]
    for _ in range(length-1):
        next_words = word_dict.get(current_word, None)
        if not next_words:
            current_word = random.choice(list(word_dict.keys()))
        else:
            current_word = random.choice(next_words)
        output.append(current_word)
    return ' '.join(output)

# 3. User prompt
start = input("Enter a starting word: ")
generated = generate_text(start, length=50)

print("\nGenerated Text:\n")
print(generated)

