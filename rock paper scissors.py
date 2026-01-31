import random
c=random.choice(["rock","paper","scissors"])
u=input("ENTER ROCK, PAPRE, SCISSORS: ")
u=u.lower()
print("COMPUTOR CHOOSE",c)
print("YOU CHOOSE",u)
if c==u:
    print("IT IS A TIE")
elif (u=="rock" and c=="scissors") or (u=="paper" and c=="rock") or (u=="scissor" and c=="paper"):
    print("YOU WIN !")
else:
    print("YOU LOST THE GAME!")     
