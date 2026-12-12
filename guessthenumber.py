# python random


import random

#print(randy)

userguess = input("Enter your range number :")
counter = 0
if userguess.isdigit():
    userguess = int(userguess)
    randy = random.randrange(0,userguess + 1)
    if userguess <= 0:
        print("Please enter number greater than zero :")
        quit()
else:
    print("Please enter a digit :")
    quit()
while True:
    makeaguess = input("Enter your guess number:")
    if makeaguess.isdigit():
        makeaguess = int(makeaguess)     
        if makeaguess == randy:
            print("Your guess is correct :)")
            print(f"Your hidden number was {randy}")
            print(f"You took total {counter} turns")
            break
        if makeaguess < randy:
            print("Your Guess is smaller than hidden number.")
            counter += 1
            continue
        elif makeaguess > randy:
                print("Your Guess is bigger than hidden number.")
                counter += 1
                continue
    else:
         print("Please enter valid number :")
    break



