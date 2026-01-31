import random

no=int(random.randint(10,20))
playing=True
print("I WILL GENERATE A NUMBER BETWEEN 10-20 TRY TO GUESS IT: ")
while playing:
    a=int(input("ENTER THE NUMBER: "))
    if a==no:
        print("YOU WIN THE GAME!!")
        break
    else:
        if a>no:
            print("THE ENTERED NUMBER IS TOO HIGH !")
        else:
            print("THE ENTERED NUMBER IS TOO LOW !")               