# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1

n =  int(input("Enter the number: "))

##Reverse Number

# for i in range(n, 0, -1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

## Polindrome check

# for i in range(1, n+1):
#     for j in range(i, 0 ,-1):
#         print(j, end=" ")
#     for j in range(2, i+1):
#         print(j, end=" ")
#     print()

## Binary Pattern

# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print((i+j)%2, end=" ")
#     print()

## Hollow square:

# for i in range(1, n+1):
#     for j in range(1, i+1):
#         if j == 1 or i == j or i == n:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


## Square number:

# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(j, end=" ")
#     print()

## Row Num Pattern

# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(i, end=" ")
#     print()

## Diamond Number Pyramid
# for i in range(1, n+1):
#     print(" " * (n-i), end="")
#     for j in range(1, i+1):
#         print(i, end=" ")
#     print()
# for i in range(n-1, 0, -1):
#     print(" " * (n-i), end="")
#     for j in range(1, i+1):
#         print(i, end=" ")
#     print()

## Diamond Pattern

# for i in range(1, n+1):
#     print(" " * (n-i) + "* " *i)
# for i in range(n-1, 0, -1):
#     print(" " * (n-i) + "* " *i)

### Checker Pattern:
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         if (i+j) % 2:
#             print("#", end="")
#         else:
#             print("*", end="")
#     print()

# ## Continous Alphabet
#
# ch = 65
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(chr(ch), end="")
#         ch = ch + 1
#     print()

# ## Continous number
# num = 1
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print(num, end="")
#         num += 1
#     print()

#### Alpha Triangle
# for i in range(1, n+1):
#     for j in range(i):
#         print(chr(65+j), end="")
#     print()

#### Right Pascal pattern
# ##upper part
# for i in range(1, n+1):
#     for j in range(1, i+1):
#         print("*" , end="")
#     print()
# ## Lower part
# for i in range(n-1, 0, -1):
#     for j in range(1, i+1):
#         print("*", end="")
#     print()

#### Hollow square

# for i in range(1, n+1):
#     for j in range(1, n+1):
#         if i == 1 or j ==1 or i == n or j == n:
#             print("*", end="")
#         else:
#             print(end=" ")
#     print()

### Lower pyramid
# for i in range(n, 0, -1):
#     print(" " * (n-i) + "* " * i)

#### Left angle triangle
# for i in range(1, n+1):
#     print("*" * i)
#
# ## Right angle triangle
#
# for i in range(1, n+1):
#     print(" " * (n-i) + "*" * i)


