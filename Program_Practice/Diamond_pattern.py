n = int(input("Enter the Values: "))

## Upper part
for i in range(1, n+1):
    print(" " * (n-i) + "* " * i)
## Lower Part
for j in range(n-1, 0 ,-1):
    print(" " * (n - j) + "* " * j)

#      *
#     * *
#    * * *
#   * * * *
#  * * * * *
# * * * * * *
#  * * * * *
#   * * * *
#    * * *
#     * *
#      *