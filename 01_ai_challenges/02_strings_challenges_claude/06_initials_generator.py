full_name = "  john michael smith  "
cleaned_name = full_name.strip().split() # list version
cleaned_full_name = " ".join(cleaned_name).title() # Title cased version
short_name = cleaned_name[0].capitalize()

j_init1 = cleaned_name[0][0]
m_init = cleaned_name[1][0]
s_init = cleaned_name[2][0]

initials = ".".join([j_init1, m_init, s_init])

acronym = "".join([j_init1, m_init, s_init]).upper()


print(f"Cleaned name: '{cleaned_full_name}'")
print(f"Initials:     '{initials.upper()}'")
print(f"Short name:   '{short_name} {s_init.capitalize()}.'")
print(f"Acronym:      '{acronym}'")









