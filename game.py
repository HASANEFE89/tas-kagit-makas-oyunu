import random



CHOICES = ["rock", "paper", "scissors"]



def get_computer_choice():
    return random.choice(CHOICES)



def determine_winner(user, computer):
    if user == computer:
        return "draw"
    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "win"
    return "lose"