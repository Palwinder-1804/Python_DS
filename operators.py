# Operators in python 
'''
1. Arithmetic operators
2. Comparison operators
3. Assignment operators
4. Logical operators
5. Identity operators
6. Membership operators
7. Bitwise operators
'''

'''
+, - ,>=, and, or ==> these are the operators

25 + 30 , true and false ==> 25 , 30 true, false are the operands
operators are the symbols
operands are the values
'''


# Arithmetic operators
'''
+ -- addition
- -- subtraction
* -- multiplication
/ -- Division
% -- modulus operator
** -- exponentiation
// -- floor division
'''

# a=5
# b=2
# print(a+b)
# print(a-b)
# print(a/b)
# print(a*b)
# print(a%b)
# print(a//b)
# print(a**b)
# print("---------------------")

# Comparison operators
'''
== -- Equal to
!= -- Not equal to
> -- Greater than
< -- Less than
>= -- Greater than or equal to
<= -- Less than or equal to
'''

# a=30
# b=20

# print(a==b)
# print(a!=b)
# print(a<=b)
# print(a>=b)
# print(a>b)
# print(a<b)
# print("---------------------")

# Assignment operators
'''
= -- assignment
+= -- add and assignment
-= -- subtract and assignment
*= -- multiply and assignment
/= -- divide and assignment
%= -- modulus and assignment
**= -- exponentiation and assignment
//= -- floor division and assignment
'''

# a=15

# a+=5
# print(a)

# a-=5
# print(a)

# a*=5
# print(a)

# a%=5
# print(a)


# Logical operators
'''
and -- logical AND
or -- logical OR
not -- logical NOT  - unary operator
'''

# a=True
# b=False
# a=15>10 ## True
# b=15<10 ## False
# print(a and b)
# print(a or b)
# print(not a)
# print(not b)
# print("---------------------")

# Identity Operators

'''
is == is not 
'''
# a=5.0
# b=5

# print(a is b)
# print(a is not b)
# print("---------------------")


# membership Operators

'''
in ==>> checks the membership in a sequence
not in ==>> checks the non-membership in a sequence
'''
a=5
b=[1,2,3,4,5]  ## List Data Sturcture

print(a in b)
print(a not in b)
print("---------------------")

# Bitwise Operator
'''
& -- AND
| -- OR
~ -- NOT # it will change the sign of the number
<< -- Left Shift # it will multiply the number by 2**shift_value
>> -- Right Shift # it will divide the number by 2**shift_value
'''
# a=10
# b=4

# print(a&b)
# print(a|b)
# print(~a)
# print(a<<b)
# print(a>>b)
# print("---------------------")


# Taking the input from the user

a= int(input("Enter the first number: "))
b= int(input("Enter the second number: "))

print(f"The sum of {a} and {b} is {a+b}")






