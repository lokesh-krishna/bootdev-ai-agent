from config import MAX_CHARS
from functions.get_file_content import get_file_content

print("First test")
print(get_file_content("calculator", "main.py"))
print("\n")
print("Second test")
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n")
print("Third test")
print(get_file_content("calculator", "/bin/cat"))
print("\n")
print("Fourth test")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
