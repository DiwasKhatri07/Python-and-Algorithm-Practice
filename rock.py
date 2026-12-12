# questions - rock , paper , scrissors game

import random 

computer = random.choice(["rock", "paper", "scissors"])

user = input("Enter yourr choice :").lower()


if user == computer:
    print(f"both choose {user} -> Status - Tie ")

elif user == "rock" and computer == "scissors":
    print(f"computer choose {computer} -> Status - You Win ")

elif user == "paper" and computer == " rock ":
    print(f"computer choose {computer} -> Status - You Win")

elif user == "scissors" and computer == "paper ":
    print(f"computer choose {computer} -> Status - You Win")

elif user == "rock" and computer == "paper":
    print(f"computer choose {computer} -> Status - You Lose ")

elif user == "paper" and computer == "scissors":
    print(f"computer choose {computer} -> Status - You Lose ")

elif user == "scissors" and computer == "rock":
    print(f"computer choose {computer} -> Status - You Lose ")

else:
    print("beyond my code :D")


