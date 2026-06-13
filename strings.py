# Strings
# it can be written in the single quotes and the double quotes
# It is immutable datatype
# Slicing is allowed in it



# s="Komal"
# print(type(s))
# print(len(s))



# t="My name is Manmeet Singh and i work in chandigarh"
# print(len(t))


# Slicing in a String
# Slicing means taking out a subpart of a string
# Syntax ==>  str_name[start:stop:step]

# a="Jatin Dhuper"
# print(a[2:5])   # tin
# print(a[3:]) # in Dhuper
# print(a[5])   #  
# print(a[1:11:3]) # anhe
# print(a[::-1])  #repuhD nitaJ
# print(a[:-1])
# print(a[2:-2])
# print(a[1:10:-2])  # error because we cannot take negatie step after 1
# print(a[10:1:-2])

#Some of the pre defined functions of the strings

# s1="Sumit"
# s2="Sharma"

# print(s1+s2)
# print("="*50)


s4="    navjot Kaur     "

# print(s4.upper())
# print(s4.lower())
# print(s4.capitalize())


# # Stripping the empty spaces 
# # lstrip()
# # rstrip()
# # strip()

# print(s4.strip())
# print(s4.rstrip())
# print(s4.lstrip())

# a="Palwinder"
# print(s4.isalnum())
# print(s4.isalpha())
# print(s4.isnumeric())
# print(a.isalpha())

# print(s4.title())



# # traversing a string
# for i in range(len(s4)):
#     if s4[i]!=" ":
#         print(s4[i],end=" ")
        
        
# To check whether a string is palindrome or not
# mom, dad, naman

a=input("Enter a string: ")

# if(a==a[::-1]):
#     print(f"{a} is a Palindrome")
# else:
#     print(f"{a} is not a Palindrome")
    
i=0   
j=len(a)-1  
c=True
while(i<=j):   
    if a[i]!=a[j]:
        c=False
        break
    else:
        c=True
    i+=1
    j-=1
        
if c==True:
    print("It is palindrome")
else:
    print("Not a palindrome")