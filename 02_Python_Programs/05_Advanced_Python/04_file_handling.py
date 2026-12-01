from pathlib import Path

file_path = Path("sample_notes.txt")

# Write text to a file (overwrites the file if it already exists).
file_path.write_text("Python file handling example.\nPractice reading and writing files.\n",
                     encoding="utf-8")

# Read the contents back.
content = file_path.read_text(encoding="utf-8")
print(content)

# The example creates sample_notes.txt in the current working directory.
# Exercise: append one more line and read the file again.
