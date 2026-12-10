# Guess the Secret Number

## What it does
This Python game picks a secret number (67!) and asks the player to keep guessing.
After each wrong guess, it gives a temperature hint (steaming hot, hot, warm, cold, really cold, or ice cold) based on how close the guess was.
The game ends when the player guesses correctly or runs out of 10 tries, and it reports how many attempts it took.

## How to run it
1. Make sure Python 3 is installed.
2. Download the `guess_secret_number.py` file.
3. In a terminal, run: `python guess_secret_number.py`
4. Type a whole number each time you're asked to guess.

## Screenshot
![Guess the Secret Number running](screenshot_guess_secret_number.png)

## AI and outside help
I used Copilot to review if my code met the rubric expectations.
## Discussion
Login systems keep a counter of failed attempts for each account, just like my user_attempts variable. 
Each time a wrong password is entered, the counter goes up, and the system compares it to a set limit, like my limit of 10 tries. 
Once the limit is reached, the system locks the account for a period of time or offers extra verification, which is similar to how my loop uses break to stop the game. 
This limit is important; without it, someone could guess passwords forever, and a loop that never ends is compromising security as well as a bug.
