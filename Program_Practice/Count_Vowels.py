str = input("Enter a string: ")

count = 0
letter = []
for ch in str:
    if ch.lower() in 'aeiou':
        letter.append(ch)
        count += 1
print(count)
print(letter)