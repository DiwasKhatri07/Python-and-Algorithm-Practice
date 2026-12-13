"""
Your mission:

Create a game where the computer chooses a random number between 1 and 100, and the player must guess it.

Requirements:
1. Import random.
2. Generate a random number between 1 and 100.
3. Ask the user to guess the number.
4. If the guess is too high, print "Too High!".
5. If the guess is too low, print "Too Low!".
6. If correct, print "Congratulations! You Won!".
7. Count the total attempts.
8. End the game when the user guesses correctly.
Bonus challenges:
- Give the player only 7 attempts.
- Display the remaining attempts.
- Ask whether they want to play again.

Python concepts you'll practice:
- random.randint()
- while loops
- if / elif / else
- Functions
- Variables and counters
Try coding it yourself. Send me your code and I'll review it out of 10.
"""
import random
import time

number = random.randint(1, 100)
at = 0

while True:
    guess = int(input("Guess The Number - "))
    at += 1
    if guess > number:
        print("Too High!")
        print(f"Attempts Left - {7 - at}")
    elif guess < number:
        print("Too Low!")
        print(f"Attempts Left - {7 - at}")
    else:
        print(f"Congrats You Guessed My Code In {at} Attempts")
        break
    if at == 7:
        print(f" Limit SLAYYYYYY ))) The number was {number}.")
        break
    elif at  == 6:
        print("Last Attempt :))")
        
play = input("Do You Want To Play Again ? (yes/no) - ").lower()
while play == "yes":
    number = random.randint(1, 100)
    at = 0
    guess = int(input("Guess The Number - "))
    at += 1
    if guess > number:
        print("Too High!")
        print(f"Attempts Left - {7 - at}")
    elif guess < number:
        print("Too Low!")
        print(f"Attempts Left - {7 - at}")
    else:
        print(f"Congrats You Guessed My Code In {at} Attempts") 
else:
    print("Thanks For Playing :))")

time.sleep(2)
print("Game Over :DDDDDDD  :))")
        
