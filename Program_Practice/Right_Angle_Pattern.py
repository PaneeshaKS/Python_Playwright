### Right Angle triangle:

#### Approach - 1 #####
n = int(input("Ënter the value: "))
for i in range(1, n+1):
    for j in range(i):
        print("*", end="")
    print()
#### Approach- 2 #####
for a in range(1, n+1):
    print("*" * a)

# ### Reverse triangle
# for b in range (n+1, 0 , -1):
#     print("*" * b)
#
# ### Left angle triangle
#
# for p in range(1, n+1):
#     print(" " * (n-p) + "*" * p)

