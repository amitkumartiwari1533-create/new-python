##while loop
""". works on the basis of condition
*syntax:- while condtion 
    this loop will stop when the condition become false"""
# a=0
# while a<10:
#     print(a)
#     a=a+1
 
# a=10
# while a>=0:
#     a=a-1
#     print(a)

'break:- break the loop when ever breakkey word is encounterded'

# for i in range(1,11):
#     print(i)
#     if i==6:
#         break

# a=1
# while a<=10:
#     print(a)
#     a=a+1
#     if a==6:
#         break

'continue:-stops a particular iteration when ever continue is encountered it will not stop loop'
# for i in range(1,11):
#     if i==6:
#         continue
#     print(i)

'else:- if break keyword is encountered else will not execute'
'but if no break is encounted else block will definitely exexute '
for i in (1,6):
    if i==4:
        break
    print(i)
else:
    print("break is not execute")