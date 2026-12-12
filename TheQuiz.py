# A Simple Quiz Game made in Python is a beginner-friendly 
# that asks users a series of questions and checks their answers.
# The program keeps track of the player's score and displays the final result at the end of the quiz. 
# It helps users learn basic Python concepts such as variables, loops, conditional statements, functions, 
# and user input while creating an interactive and enjoyable experience.

username = input("Enter your name warrior :")
print(f"Welcome to the trial ! {username}")

print("Answer this simple 5 Question and you'll pass the test :")
score = 0
continuePlay = input("Do you want to play..").lower()
if continuePlay == "yes":
    print(f"Welcome {username}")

    answer = input("What is Iron Man's real name? ").lower()
    if answer == "tony stark":
            print("Correct !")
            score += 1
    else:
            print("Incorrect !")

    answer = input("Which Avenger is known as the God of Thunder? ").lower()
    if answer == "thor":
        print("Correct !")
        score += 1
    else:
        print("Incorrect !")

    answer = input("What color is the Hulk when he transforms? ").lower()
    if answer == "green":
        print("Correct !")
        score += 1
    else:
        print("Incorrect !")

    answer = input("Which Avenger carries a shield made of Vibranium? ").lower()
    if answer == "captain america":
        print("Correct !")
        score += 1
    else:
        print("Incorrect !")

    answer = input("What is the name of Hawkeye's main weapon? ").lower()
    if answer == "bow and arrow":
        print("Correct !")
        score += 1
    else:
        print("Incorrect !")

print(f"Congratulation {username} you got {score}/5 correct answers :)")
print("you have got "+ str((score / 5) * 100) +"% score")