lst1 = [1, 12, 30, 14, 25, 36, 7, 38, 89]
lst2 = [1, 20, 31, 4, 25, 61, 7, 81, 91]

result = lst1+lst2
print(result)

res2 = list(set(lst1) & set(lst2))
print(res2)

