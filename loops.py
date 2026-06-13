# In python it support only two types of loops
#1. for loop
#2. while loop

#1 . range()
# range(start, stop, step_value) ==> bydefault step_value is 1

# for i in range(1,5):  # only start and step value
#     print(i)

# print("*"*50)

# for i in range(5):  # only stop value written ,here by default start==0 and step==1
#     print(i)

# print("="*50)

# for i in range(1,10,3):    
#     print(i)


# # print the table of any number using the help of for loop
# a=int(input("Enter the number : "))
# for i in range(1,11):
#     # print(a*i)
#     print(f"{a} x {i} = {a*i}")

# Using for loop to print the sum of the first n natural numbers

# n=int(input("Enter the number upto you want the sum : "))
# sum=0
# for i in range(1,n+1):
#     sum+=i   # sum=sum+i

# print(f"The sum of the first {n} natural numbers is {sum}")




'''
while(condition):
    statement1
    statement2


    increment/decrement i+=1,i-=1,etc


It will run until the condition become false

'''


# i=10
# while(i>=0):
#     print(i)
#     i-=1

# # Factorial of a number
# n=int(input("Enter the number to calculate the factorial :"))
# # in memory n changes to n-1
# f=1
# original_n=n   #5


# while(n>0):
#     f*=n
#     n-=1

# print(f"The factorial of {original_n} is {f}")


# Jump statements

'''
1. break
2. continue
3. pass
'''


#1. break statement
# for i in range(1,20):
#     if(i==5):
#         print("The break statement implemetd in this value")
#         break
#     print(i)

# # Guess the number

# a=10
# while True:
#     b=int(input("Enter the number: "))
#     if(b==a):
#         print("Hurray!! Your guess is correct")
#         break
#     else:
#         print("Try Again")

# 2. continue Statement
# Print the numbers that are divisibel by 3
# for i in range(1,20):
#     if(i%3!=0):
#         continue
#     print(i)

# 3. pass statement

# a=int(input("Enter the number :"))
# if(a%2==0):
#    pass
# else:
#     print("The number is odd")


# # do while loop
# a=10
# while True:
#     print(a)
#     if(a<10):
#         print(a)
#         a+=1
#     else:
#         break 

