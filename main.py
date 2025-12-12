import random
computer=random.choice([1,0,-1])
youI=input("Enter your word:")
dict={"s":1,"w":-1,"g":0}
if(youI not in dict ):
    print("Invalid")
else:     
   you=dict[youI]
   rdict={1:"snake",-1:"water",0:"gun"}
   print(f"you chose {rdict[you]} and computer choose {rdict[computer]} ")
   if(you==computer):
    print("Draw!!!")
   else:
    if(computer==1 and you==-1):
        print("you lose")
    if(computer==1 and you==0):
        print("you Win") 
    if(computer==-1 and you==1):
        print("you win")         
    if(computer==-1 and you==0):
        print("you lose")     
    if(computer==0 and you==-1):
        print("you win") 
    if(computer==0 and you==1):
        print("you lose") 
    
       