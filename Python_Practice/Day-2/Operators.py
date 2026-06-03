
### Arithmetic Operator (+,-,/,*,%,//)
""""
+ (Addition)
- (Subtraction)
* (Multiplication)
/ (Division)
% (Modulus)
** (Exponentiation)
// (Floor Division)
"""

a, b = 10, 3
print(a + b)  # 13
print(a ** b) # 1000

### Comparison Operator / Relational (>, <, = , <=, >=, ==)
""""
== (Equal to)
!= (Not equal to)
> (Greater than)
< (Less than)
>= (Greater than or equal to)
<= (Less than or equal to
"""

print(5 > 3)   # True
print(5 == 3)  # False


### Logical Operators (and, or, not)
""""
and (Logical AND)
or (Logical OR)
not (Logical NOT)
"""

print(True and False)  # False
print(not True)        # False


### Bitwise Operators (&,|, ^, ~, <<, >>)
""""
& (AND)
| (OR)
^ (XOR)
~ (NOT)
<< (Left shift)
>> (Right shift)
"""

print(5 & 3)  # 1
print(5 << 1) # 10

### Assignment Operators(+=, -=, *=, /=, %=, **=, //=)
x = 10
x += 5  # x = 15


#### Membership Operators (in, not in)

print('a' in 'apple')      # True
print(3 not in [1, 2, 4])  # True


### Identity Operators (is, is not)

a = [1, 2]
b = [1, 2]
print(a is b)      # False (different objects)
print(a == b)      # True (same content)


