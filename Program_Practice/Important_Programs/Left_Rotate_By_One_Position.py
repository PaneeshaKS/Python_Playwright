lst = [1,2,3,4,5,6,7]

result = lst[1:] + [lst[0]]
print(result)

## 2 shifting

result2 = lst[2:] + lst[:2]
print(result2)