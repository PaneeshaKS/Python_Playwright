lst = list(map(int, input("enter the number : ").split()))
n = len(lst) +1

expected = n * (n+1) //2
actual = sum(lst)

print(expected - actual)
