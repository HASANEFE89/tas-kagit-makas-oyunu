from game import get_computer_choice, determine_winner, CHOICES

score = {"wins": 0, "losses": 0, "draws": 0}



def show_score():
    print(f"\nScore -> You: {score['wins']} | Computer: {score['losses']} | Draws: {score['draws']}")




def play_round():
    user_input = input("\nYour choice (rock / paper / scissors): ").strip().lower()

    if user_input not in CHOICES:
        print("Invalid choice. Please type rock, paper, or scissors.")
        return

    computer = get_computer_choice()
    result = determine_winner(user_input, computer)

    print(f"\nYou: {user_input}")
    print(f"Computer: {computer}")

    if result == "win":
        print("Result: You win!")
        score["wins"] += 1
    elif result == "lose":
        print("Result: You lose!")
        score["losses"] += 1
    else:
        print("Result: Draw!")
        score["draws"] += 1

    show_score()




def main():
    print("=== Rock Paper Scissors ===")

    while True:
        print("\n1. Play")
        print("2. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            play_round()
        elif choice == "2":
            print("\nThanks for playing! Goodbye.")
            break
        else:
            print("Invalid option. Please enter 1 or 2.")



if __name__ == "__main__":
    main()