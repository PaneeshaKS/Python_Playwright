# m = int(input("Enter the number of Fibonacci numbers m: "))
n = int(input("Enter the number of Fibonacci numbers n: "))

## First Approach
a, b = 0, 1
for i in range(n):
    print("This is first")
    print(a, end=" ")
    a, b = b, a + b

## Second Approach
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
print("This is second")
print(fib(n))