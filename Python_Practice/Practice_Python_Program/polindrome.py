''''
number = (input("Enter a number: "))

if number == number[::-1]:
    print("The given number is palindrome")
else:
    print("The given number is not palindrome")
'''
####
# num = int(input("Enter a number: "))

# Negative numbers are not considered palindromes
# if num < 0:
#     print("The given number is not palindrome")
# else:
#     original = num
#     rev = 0
#     while num > 0:
#         rev = rev * 10 + num % 10
#         num //= 10
#
#     if original == rev:
#         print("The given number is palindrome")
#     else:
#         print("The given number is not palindrome")


weeks = {1:"Sunday", 2:"Monday", 3:"Tuesday", 4:"Wednesday", 5:"Thursday", 6:"Friday", 7:"Saturday"}
num = int(input("Enter a number: "))
if num in weeks:
    print(weeks[num])
else:
    print("Invalid input")


