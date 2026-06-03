n = int(input("Enter the Value of n: "))

if n % 2 == 0:
    print("Please Enter the Odd Number ")
else:
    print("First one")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if (i == 1) or (i == (n // 2 + 1)) or (i == n) or (j == 1) or j == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


if n % 2 == 0:
    print("Please Enter the Odd Number ")
else:
    print("Second one")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if (
                    j == 1 or  # left side
                    (i == 1 and j < n) or  # top
                    (i == n // 2 + 1 and j < n) or  # middle
                    (i == n and j < n) or  # bottom
                    (j == n and i != 1 and i != n // 2 + 1 and i != n)  # right side (except junctions)
            ):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()




