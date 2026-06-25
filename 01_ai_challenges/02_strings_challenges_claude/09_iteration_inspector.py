word = "Programming"
word_len = len(word)

letters = []
for char in word:
    letters.append(char)
letters_result = "-".join(letters)

uppercase_letters = []
for char in word:
    if char.isupper():
        uppercase_letters.append(char)
uppercase_result = "-".join(uppercase_letters)

lowercase_letters = []
for char in word:
    if char.islower():
        lowercase_letters.append(char)
lowercase_result = "-".join(lowercase_letters)

print(f"Word: {word}")
print(f"Letters: {letters_result}")
print(f"Uppercase letters: {uppercase_result}")
print(f"Lowercase letters: {lowercase_result}")
print(f"Length: {word_len}")
