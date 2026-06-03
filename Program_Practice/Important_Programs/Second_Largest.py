lst = list(map(int, input("Enter the list: ").split()))

res = list(set(lst))
res.sort()
print(res[-1])