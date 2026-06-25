sentence = "  the QUICK brown FOX jumps over THE lazy dog  "

cleaned_sentence = sentence.strip().lower()
title_case_sentence = cleaned_sentence.title()
words_list = cleaned_sentence.split()
reversed_sentence = " ".join(words_list)[::-1]
word_count = len(words_list) # 9
char_count = len(cleaned_sentence) # 43
first_word = words_list[0]
last_word = words_list[-1]


longest = ""
for word in words_list:
    if len(word) > len(longest):
        longest = word

initials_list = []
for word in words_list:
    initials_list.append(word[0])
initials = ".".join(initials_list).upper()

contains_fox = "fox" in cleaned_sentence
starts_with_the = cleaned_sentence.startswith("the")
ends_with_dog = cleaned_sentence.endswith("dog")
the_count = cleaned_sentence.count("the")

print(f"Original:     '{sentence}'")
print(f"Cleaned:      '{cleaned_sentence}'")
print(f"Title case:   '{title_case_sentence}'")
print(f"Reversed:     '{reversed_sentence}'")
print(f"Word count:    {word_count}")
print(f"Char count:    {char_count}")
print(f"First word:   '{first_word}'")
print(f"Last word:    '{last_word}'")
print(f"Longest word: '{longest}'")
print(f"Initials:     '{initials}'")
print(f"Contains 'fox': {contains_fox}")
print(f"Starts with 'the': {starts_with_the}")
print(f"Ends with 'dog': {ends_with_dog}")
print(f"'the' count:  {the_count}")

