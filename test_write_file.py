from functions.write_file import write_file

print("First test")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("\n")
print("Second test")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("\n")
print("Third test")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
