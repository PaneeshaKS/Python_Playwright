lst = [1,2,3,4,5]

result = [lst[-1]] + lst[:-1]
print(result)

### 2 shifts

result2 = lst[3:]+ lst[:-2]
print(result2)