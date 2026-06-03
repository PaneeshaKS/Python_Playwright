start = int(input("Enter start year: "))
end = int(input("Enter end year: "))

for i in range(start, end):
    if (i % 4 == 0) and (i % 100 != 0 or i % 400 == 0):
        print("The year is a leap year : ", i)
    else:
        print("The year is not a leap year : ", i)

