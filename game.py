from utils import get_computer_choice

def get_winner(user, computer):
    if user == computer:
        return "Draw"
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        return "User"
    else:
        return "Computer"

def play_game():
    user_score = 0
    computer_score = 0

    while True:
        user = input("\nEnter stone / paper / scissors (or exit): ").lower()

        if user == "exit":
            break

        if user not in ["stone", "paper", "scissors"]:
            print("Invalid input!")
            continue

        computer = get_computer_choice()
        print("Computer:", computer)

        winner = get_winner(user, computer)

        if winner == "Draw":
            print("It's a Draw!")
        elif winner == "User":
            print("You Win!")
            user_score += 1
        else:
            print("Computer Wins!")
            computer_score += 1

        print(f"Score -> You: {user_score} | Computer: {computer_score}")