"""
Game #1: Dice Rolling Simulator
Easy

Requirements:
- Import the random module.
- Ask the user to press Enter to roll.
- Generate a random number between 1 and 6.
- Display the dice result.
- Ask if the user wants to roll again.
- Stop when the user says no.
Bonus: Count how many times the dice was rolled.
"""


import random

roll = input("Press Enter - ")

dice = random.choice([1, 2, 3, 4, 5, 6])

print(f"You rolled a {dice}!")

print("Do you want to roll again? (yes/no)")

if "yes" in input().lower():
    roll = input("Press Enter - ")
    dice = random.choice([1, 2, 3, 4, 5, 6])
    print(f"You rolled a {dice}!")

else:
    print("Thanks for playing!")

