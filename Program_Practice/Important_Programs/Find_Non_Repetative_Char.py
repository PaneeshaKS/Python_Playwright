s = input("Enter the string: ")

for char in s:
    if s.count(char) == 1:
        print(char)
