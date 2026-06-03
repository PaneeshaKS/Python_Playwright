num = list(map(int, input("Enter a number: ").split()))
lst = []
dup = []
for i in num:
    if i not in lst:
        lst.append(i)
    else:
        dup.append(i)
print("Unique Keys", lst)
print("Duplicates", dup)


