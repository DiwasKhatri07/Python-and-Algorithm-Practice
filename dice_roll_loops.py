import random

dice = random.randint(1, 6)

def roll():
    input("Enter - ")
    return dice
roll_count = 0
if roll() == dice:
    roll_count += 1
    print(f"You rolled a {dice}!")

while True:
    print("Do you want to roll again? (yes/no)")
    if "yes" in input().lower():
        dice = random.randint(1, 6)
        roll_count += 1
        print(f"You rolled a {dice}!")
    else:
        print(f"Thanks for playing! You rolled the dice {roll_count} times.")
        break

