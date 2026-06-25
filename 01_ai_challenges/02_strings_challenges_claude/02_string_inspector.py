sentence = "the quick brown fox jumps over the lazy dog"
total_length = len(sentence)
o_count = sentence.count("o")
first_fox = sentence.find("fox")
contains_cat = "cat" in sentence
first_char = sentence[0]
last_char = sentence[-1]
print(f"Sentence:        {sentence}")
print(f"Total length:    {total_length}")
print(f"Letter 'o' count: {o_count}")
print(f"First 'fox':     {first_fox}")
print(f"Contains 'cat':  {contains_cat}")
print(f"First character: {first_char}")
print(f"Last character:  {last_char}")
