# guess_secret_number.py
# =========================================================
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Student Name: Joana Johnson Henry
# Date: 9/14/2026
# File: guess_secret_number.py
#
# Description:
# Player keeps guessing a secret number until correct or exceeds 10 tries
# Reports temperature (too cold/too hot)  after each guess 
# relative to the proximity of each guess to the secret number, and the
# total number of attempts once they succeed.
# Uses: variables, input(), int(), while loop, if/elif/else
# =========================================================

#Start Code

secret_number = 67
user_attempts = 0
print("Hi there! Welcome to Guess the Secret Number Game!!")
guess = int(input("What is your guess? "))
user_attempts = user_attempts + 1

#Loop that runs until user guesses correctly OR attempts reached 10 tries
while guess != secret_number:
#Calculate how close the user is to the secret number
    difference = abs(secret_number - guess)

#Use temperature to tell relative distance
    if difference <= 5:
        print("You're steaming hot!")
    elif difference <= 15:
        print("You're hot!")
    elif difference <= 30:
        print("You're warm...")
    elif difference <= 50:
        print("You're cold.")
    elif difference <= 100:
        print("You're really cold.")
    else:
        print("You're ice cold.")

#The limit to the attempts will be 10 tries
#If the user does not guess right within 10 tries, it will break and loop and stop the program
#It does not run forever
    if user_attempts == 10:
        print("Good guesses! The secret number was 67 :-)")
        break
    guess = int(input("Guess again: "))
    user_attempts = user_attempts + 1

#Convert to string so it can be concatenated
final_attempts = str(user_attempts)

if guess == secret_number:
#An extra measure just in case user guesses right on first try
#It has correct grammar
    if user_attempts == 1:
        print("You got it! Congratulations! It took you " + final_attempts + " attempt! :-)")
    else:
        print("You got it! Congratulations! It took you " + final_attempts + " attempts! :-)")

#End Code
