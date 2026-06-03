n = input("Enter the string : ").split()

unique = {}

for i in n:
    if i in unique:
        unique[i] += 1
    else:
        unique[i] = 1
print(unique)

text = input("Enter the string : ")
frequency = {}
for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

for ch, freq in frequency.items():
    print(f"{ch}: {freq}", end=" ,")
