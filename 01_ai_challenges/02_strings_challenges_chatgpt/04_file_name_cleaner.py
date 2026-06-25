filename = "   python_notes.TXT   "
cleaned_filename = filename.strip().lower().replace(".txt", ".md")

starts_with_python = cleaned_filename.startswith("python")
ends_with_md = cleaned_filename.endswith(".md")

print(f"Original: '{filename}'")
print(f"Cleaned: '{cleaned_filename}'")
print(f"Starts with 'python': {starts_with_python}")
print(f"Ends with '.md': {ends_with_md}")
