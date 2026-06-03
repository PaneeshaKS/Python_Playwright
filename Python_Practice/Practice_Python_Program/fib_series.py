num =  int(input("Enter a number: "))
a,b = 0,1
for i in range(num):
    print(a,end=" ")
    a , b = b, a+b

### 2nd way of doing this
'''
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

n = int(input("Enter a number: "))
print(fib(n))
'''
