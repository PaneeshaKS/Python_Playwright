num = int(input("Enter a number: "))
if num < 2:
    print("Not a prime number")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not a prime number")
#             break
#         else:
#             print("Prime number")

for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
        print("Not a prime number")
        break
else:
    print("Prime number")


##### Range of Prime:

start = int(input("Enter the Starting number: "))
end = int(input("Enter the Ending number: "))

if start < end:
    for num in range(start, end+1):
        if num > 1:
            for i in range(2, int(num**0.5)+1):
                if num % i == 0:
                    break
            else:
                print(num, end=' ')
else:
    print("Starting number is smaller than Ending number")




