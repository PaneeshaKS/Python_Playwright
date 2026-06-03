n = int(input("Enter the value: "))

for i in range(1, n+1):
    for j in range(1, n+1):
        if (i+j)% 2:
            print("#", end="")
        else:
            print("*", end="")
    print()


""""
* # * # *
# * # * #
* # * # *
# * # * #
* # * # *

"""