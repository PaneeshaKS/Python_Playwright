# num = int(input("Enter the number : "))
#
# if num >1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")

### Range of prime number:

start =  int(input("Enter the start number : "))
end = int(input("Enter the end number : "))

print(f"Prime numbers between {start} and {end}")

for num in range(start, end+1):
    if start > 1:
        for i in range(2, (num**0.5) +1):
            if num % i == 0:
                break
        else:
            print(num, "is a prime number")


# start = int(input("Enter the start number: "))
# end = int(input("Enter the end number: "))
#
# print(f"Prime numbers between {start} and {end}:")
#
# for num in range(start, end + 1):
#     if num > 1:
#         # Check divisors up to sqrt(num)
#         for i in range(2, int(num**0.5) + 1):
#             if num % i == 0:
#                 # Not a prime
#                 break
#         else:
#             # Loop completed without breaking => prime
#             print(num)