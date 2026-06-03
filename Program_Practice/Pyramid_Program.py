n = int(input("Enter the values : "))

print("First Pyramid")
for i in range(1, n+1):
    ## Just have to give space after the *
    print(" " * (n-i) + "* " * i)

print("Second Pyramid")
for i in range(1, n+1):
   if i % 2 != 0:
        print(" " * (n-i) + "* " * i)