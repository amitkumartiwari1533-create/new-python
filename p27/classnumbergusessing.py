import random
num=random.randint(1,100)
tries=0
while True:
    gussed=int(input("guss the number between 1-100 :-  "))
    tries=tries+1
    if gussed==num:
        print(f"congratulation you found your number in {tries} tries")
        break
    elif gussed > num:
        print("sorry you need to go lower :- ")
    elif gussed<num:
        print("sorry you have to go little upper :- ")