text = "Python is amazing!"
full_text = text[:]
first_6_char = text[:6]
last_8_chars = text[-8:]
is_index = text.find('is') # store the index separately. # correction
middle_word = text[is_index:is_index + 2] # then use it to slice 
reversed_text = text[::-1]
every_2nd_char = text[::2]
without_first_and_last_char = text[1:-1]
print(f'Full text:      \'{full_text}\'')
print(f'First 6 chars:  \'{first_6_char}\'')
print(f'Last 8 chars:   \'{last_8_chars}\'')
print(f'Middle word:    \'{middle_word}\'')
print(f'Reversed:       \'{reversed_text}\'')
print(f'Every 2nd char: \'{every_2nd_char}\'')
print(f'Without first & last: \'{without_first_and_last_char}\'')

