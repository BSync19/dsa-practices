"""This game is purely based on simple logic the computer get his freedom to choose while player can choose 
any and make sure to play and give me product this is my first game... Thank you
"""

import random
print("Rock Paper and scissors\n Welcome to Rock Paper and Scissors...")
player_name = input("Enter your name Player1: ")
print(f"Hi {player_name}, Im Bot your Opponent..")
print("Lets start...")
options = ("rock", "paper", "scissors")
player_choice = input("Enter your choice (rock, paper, scissors): ").lower()
computer_choice = random.choice(options)

print(f"Player Choice: {player_choice}\nComputer Choice: {computer_choice}")
if(player_choice == computer_choice):
    print("Tie")
elif((player_choice == "rock" and computer_choice == "scissors") or 
     (player_choice == "scissors" and computer_choice == "paper") or 
     (player_choice == "paper" and computer_choice == "rock")):
    print(f"{player_name} Wins!")
elif player_choice in options:
    print("Computer Wins")
else:
    print("Invalid choice! Please enter rock, paper, or scissors.")