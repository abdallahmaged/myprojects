import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    secret_number = random.randint(1,10)

    count = 0
    guess = 0

    while guess != secret_number:
        user_number = input("Guess a number between 1 and 10: ")

        if not user_number.isdigit():
            print("Invalid input. Please enter a number.")
            continue

            

        guess = int(user_number)
        count+=1

        if guess < secret_number:
            print("Too low! Try again.")
            

        elif guess > secret_number:
            print("Too high! Try again.")
            
            
        else:
            print("Correct! You guessed the number in",count,"tries")        

number_guessing_game()    