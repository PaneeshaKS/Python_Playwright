text = input("Enter the text: ")
res = {}

for ch in text:
    res[ch] = res.get(ch, 0) + 1

print(res)

