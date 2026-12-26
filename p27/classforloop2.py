'Question1. use a loop print("hello world") user input count n'
# n=int(input("tell the number you want to type:-"))
# for i in range(n):
#     print("hello world")

'Question2. print number 1 to n'
# n=int(input("tell number:- "))
# for i in range(1,n+1):
#     print(i)
    
'Question3. print number decreasing order n to 1'
# n=int(input("tell no."))
# for i in range(n,0,-1):
#     print(i)

'Question4. sum of natural number(1 to n )'
# n=int(input("tell the number you want to add:- "))
# s=0
# for i in range(1,n+1):
#     s=s+i
# print(f"your sum is {s}")

'Question5. Factorial of a number'
# n=int(input("which number factorial you want:- "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(f"your factorial is {fact}")
        
'Question6. Sum of even and odd number'
# n=int(input("tell the number:- "))
# sum_even=0
# sum_odd=0
# for i in range(n+1):
#     if i%2==0:
#         sum_even=sum_even+i
#     else:
#         sum_odd=sum_odd+i
# print(f"sum of even number is{sum_even} and odd is {sum_odd}")

'Question7. Print all factor of a number'
# n=int(input("what number factor I want to find:- "))
# for i in range(1,n+1):
#     if n%i==0:
#             print(i)

'Question8. Print the sum of all factor'
# n=int(input('what number factor I want to sum:- '))
# factor_sum=0
# for i in range(1,n+1):
#     if n%i==0:
#         factor_sum=factor_sum+i
# print(f"sum of {n} factor is {factor_sum}")

# 'Question9. Power calculation (a^b)'
# a=int(input("tell your value:- "))
# b=int(input("tell your exponent:-"))
# p=1
# for i in range(b-1):
#     p=p*a
# print(f"After power your answer is {p}")

'Question10. Prime Number check'
# n=int(input("give your number(prime check):- "))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count=count+1
# if count==1:
#     print(" your number is unity number ")

# elif count==2:
#     print(" your number is prime ")

# else:
#     print(" your number is composite ")
    
#Break:-
# n=int(input("give number (prime check):-"))
# for i in range(2,n):
#     if n%i==0:
#         print("sorry your number is composite")
#         break
# else:
#     print("your number is prime ")