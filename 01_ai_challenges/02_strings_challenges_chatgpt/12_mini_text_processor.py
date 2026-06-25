text = " Python is fun and Python is powerful "

cleaned_text = text.strip().lower().split()

total_words = len(cleaned_text)

unique_words = len(set(cleaned_text))

word_count = {}

for word in cleaned_text:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print(word_count)

highest_count = 0
most_freq_word = ""

for word in word_count:
    if word_count[word] > highest_count:
        highest_count = word_count[word]
        most_freq_word = word

print(f"Total words: {total_words}")
print(f"Unique words: {unique_words}")
print(f"Most frequent word: {most_freq_word}")