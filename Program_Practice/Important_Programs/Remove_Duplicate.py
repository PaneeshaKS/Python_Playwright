num = list(map(int, input("Enter the number: ").split()))

val = set()

for i in num:
    if i not in val:
        val.add(i)
print(val)