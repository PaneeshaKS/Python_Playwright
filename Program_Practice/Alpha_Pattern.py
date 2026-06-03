from faker.utils.decorators import lowercase

n = int(input("Enter the value of n: "))

for i in range(1, n+1):
    for j in range(i):
        print(chr(65+j) , end="")
    print()

# A
# AB
# ABC
# ABCD
# ABCDE
# ABCDEF