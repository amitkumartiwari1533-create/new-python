'Question1.Print each digit(Reverse oder)'
# a=int(input("enter a number:- "))
# while a>0:
#     print(a%10)
#     a=a//10

'Question2. Sum of Digit'
# a=int(input("enter a number:- "))
# s=0
# while a>0:
#     s=s+a%10
#     s=a//10
# print(s)

'Question3. Reverse a Number'
# a=int(input("enter a number:- "))
# rev=0
# while a>0:
#     rev=rev*10+a%10
#     a=a//10
# print(f"your number reverse is {rev}")

'Question4. Palindromic Number Check'
# a=int(input("enter a number:- "))
# rev=0
# copy=a
# while a>0:
#     rev=rev*10+a%10
#     a=a//10
# if rev==copy:
#     print("palindromic")
# else:
#     print("not palindromic")

'Question5.Automorphic Number'
# a=int(input("enter a number:- "))
# dup=a
# sque=a**2
# count=0
# while a>0:
#     count=count+1
#     a=a//10
# extract=sque%(10**count)
# if extract==dup:
#     print("number is automorphic")
# else:
#     print("number is not automorphic")