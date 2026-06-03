lst = [100,40,30,150,65,70,80,90]

largest = max(lst)
lst.remove(largest)
sec_large = max(lst)
lst.remove(sec_large)
third_large = max(lst)

result = largest + sec_large + third_large

print(f"{largest} + {sec_large} + {third_large}= {result}")

#### second approach
lst1 = [100,40,30,150,65,70,80,90]

first = 0
second = 0

for i in lst1:
    if i > first:
        second = first
        first = i
    elif i>second:
        second = i
print(str(first) + " + " + str(second) + " = " + str(first + second))
