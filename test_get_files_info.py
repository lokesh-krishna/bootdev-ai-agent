from functions.get_files_info import get_files_info

print("First test")
print(get_files_info("calculator", "."))
print("\n")
print("Second test")
print(get_files_info("calculator", "pkg"))
print("\n")
print("Third test")
print(get_files_info("calculator", "/bin"))
print("\n")
print("Fourth test")
print(get_files_info("calculator", "../"))
