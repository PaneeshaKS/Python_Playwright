# Spaces → " " * value
# Symbols → "*" * value
# ✔ Think in terms of:
# Rows (i)
# Columns (j)


n =  int(input("Enter the value of n: "))

##Upper part
for i in range(1, n+1):
    print("*" * i)
## lOWER PART
for j in range(n-1,0,-1):
    print("*" * j)

# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *