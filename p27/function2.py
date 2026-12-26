# def brother(name):
#     print(f"hello your name is {name}")
# brother("John")
# brother("Alice")


##parameters and arguments

''' YOU CAN HAVE MULTIPLE ARGUMENTS AND PARAMERTERS '''
# def addition(a,b,c):
#     print(f"your 3 numbers sum is {a+b+c}")

# addition(12,12,12)

##types of arguments/parameters
#1.positional arguments

# def info(name,age,number,email):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")
    
    
"""##Situation1--> you have to provide age before name"""

""" you have default/keyword arguments"""
# info(age=25,name="John",number=123456789,email="john@example.com")
# info("amit",22,email="asdefr",number=987654321)

"""you cannot use any positional argument after keyword argument"""


"""##Situation2--> you dont have the number of one student"""

"""here you can use default arguments"""
# def info(name,age,email,number=None):
#     print(f"your name is {name}")
#     print(f"your age is {age}")
#     print(f"your number is {number}")
#     print(f"your email is {email}")
    
# info("harsh",23,"harsh@example.com",123)

"""#after default parameter you cannot write normal parameters"""



##Stack memory

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")
    
# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()

##return keyword
"""ek baar function ke andar return aa gaya to function ka execution waha pe ruk jaata hai 
   aur function ke andar jitne bhi return ke baad statements hai wo execute nahi hote"""
# def hello():
#     return "hello bhai"
#     return "kya haal hai"

# a= hello()
# print(a)

"""Question: print number from 1 to 500 using function and return keyword
   you can not use for loop
   you can not use while loop
   you can not write print 1000 times
"""
# def number(n):
#     if n==500:
#         return None
#     print(n)
#     number(n+1) 
# number(1)

def number(n):
    if n==500:
        return None
    number(n+1) 
    print(n)
number(1)