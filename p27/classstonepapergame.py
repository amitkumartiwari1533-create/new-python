import random
csore=0
hscore=0
while True:
    print(f"current score you{hscore} computer{csore}\n")
    
    user=int(input("1 for stone , 2 for paper , 3 for scissors chooes:-  "))
    
    com=random.randint(1,3)
    
    if user==1 and com==3:
        hscore=hscore+1
        print("you won this round \n")
    
    elif user==2 and com==1:
         hscore=hscore+1
         print("you won this round \n")
    
    elif user==3 and com==2:
         hscore=hscore+1
         print("you won this round \n")
         
    elif user==com:
        print("it was draw")
    
    if csore==5:
        csore=csore+1
        print("computer won this game 🤬")
        
    else:
        print("you won this game 🥳")
    
    