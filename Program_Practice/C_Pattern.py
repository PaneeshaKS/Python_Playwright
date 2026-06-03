n = int(input("Enter the Number : "))


for i in range(1, n+1):
    for j in range(1, n+1):
        if i == 1 or (i == n and j > 1) or j == 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()



for i in range(1, n + 1):
    for j in range(1, n + 1):
        if (i==1 and j==1) or (i==n and j==1):
            print(" ", end=" ")
        if (i == 1 and j >1) or (i == n and j > 1) or j == 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()