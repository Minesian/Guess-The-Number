import random as rd

# the game
def gtn():

# variables
    n = rd.randint(1, 20)
    attempts = 0
    guess = None

# guess and attempts
    while guess != n and attempts < 5:
        guess = int(input("Guess: "))
        attempts += 1

        if guess > n:
            print("Too high!")
        elif guess < n:
            print("Too low!")
        else:
            print("Correct!")
            print("Attempts:", attempts)
 # loss
    if guess != n:
        print("You lost!")
        print("The number was:", n)

# replay
    while True:
        rpl = input("Replay? (y/n): ")
        if rpl == "y":
            gtn()
        elif rpl == "n":
            print("Thanks for playing!")
            break
        else:  
            print("Invalid input. Please enter 'y' or 'n'.")

gtn()
