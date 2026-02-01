# Number Guessing game 🎯
# Author: Naitik Baliyan 
# This is a simple commannd line game where the user has to guess a number between 1 to 100.
import random 
#generate a random number between 1 to 100 
secret_number = random.randint(1, 100)
attempts = 0
print("Welcome to the Number guessing game ! 💡")
print("I have selected a number between 1 to 100, Let's see if you can guess it or not. 🤔")
print("Good Luck ! 🍀")
while True:
    guess = input("Enter your guess: ")
    attempts += 1
    try:
        guess = int(guess)
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 to 100. 🚫")
            continue
    except ValueError:
        print("Invalid input! Please enter a valid number. ❌")
        continue
    if guess < secret_number:
        print("Too low! Try again. 📉")
    elif guess > secret_number:
        print("Too high! Try again. 📈")
    else:
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts! 🎉")
        break