# nested loops


# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()    


# # printing pattern 
# # *
# # * *
# # * * *
# # * * * *
# # * * * * *  

# for i in range(5):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()    

# *       *
# * *     *
# *   *   *
# *     * *
# *       * 

# for i in range(5):
#     for j in range(5):
#         if(j==0 or j==4 or i==j):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# * * * * * 
#   * * * *
#     * * *
#       * *
#         *


# rows=5
# for i in range(rows):
#     for k in range(rows-i):
#         print("*",end=" ")
#     for j in range(i):
#         print(" ",end=" ")
    
#     print)


# user= int(input("Enter the number:"))
# count=0
# sum =0
# while(user>0):
#     count+=1
#     digit=user%10
#     sum+=digit    
#     user//=10    #256//10=25
# print("the number of digits in a number are : ",count)
# print(f"The sum of the digits of a number is : {sum}")



while True:
    user=int(input("Enter any number:"))
    if(user==0):
        break
    else:
        print("try agian")

