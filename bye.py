import random

number = random.randint(1,20)

for i in range(3):
    guess = int(input("Guess the number"))

    if guess == number:
        print("You won!")
        break
    elif number > guess:
        print("Too low!")
    else:
        print("Too high!")
