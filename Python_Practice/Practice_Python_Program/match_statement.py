#
#
# for week in range(1,9):
#     match week:
#         case 1:
#             print("Sunday")
#         case 2:
#             print("Monday")
#         case 3:
#             print("Tuesday")
#         case 4:
#             print("Wednesday")
#         case 5:
#             print("Thursday")
#         case 6:
#             print("Friday")
#         case 7:
#             print("Saturday")
#         case _:print("Invalid input")
#
# print("A is greater than B") if 20>10 else print("B is greater than A")

### Second approach
# day = 4
# match day:
#     case 1 | 7 : print("Weekend")
#     case 2|3|4|5|6: print("Weekdays")
#     case _:print("Invalid input")


num = 1

# while num<=10:
#     print(num)
#     num += 1
# for i in range(1,11):
#     print(i)

# a = 2
# a = 4
# a= 6
# print(a+a+a)

dict1 = {'a':2,'b':3,'c':"Paneesha"}
print(dict1)
print(dict1['a']+dict1['b'])
print(dict1['b'])
dict1['d'] = 'sanjay'
print(dict1)
dict2 = {'a':2,'b':3,'c':4,'d':3}
print(sum(dict2.values()))