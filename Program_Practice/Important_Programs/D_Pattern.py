from Program_Practice.A_Pattern import j

n = int(input("Enter the Value of n: "))

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if (j == 1 or (i==1 and j<n) or (i == n and j<n) or (j==n and i != 1 and i != n)):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()