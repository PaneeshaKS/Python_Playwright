lst = list(map(int, input("Enter the list: ").split()))
largest = lst[0]

for i in lst:
    if i > largest:
        largest = i

print(largest)

#### Printing all numbers

for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]
print(lst)
