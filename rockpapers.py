import random

def get_computer_choice():

    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def get_user_choice():
 
    while True:
        user_input = input("Enter your choice (rock/paper/scissors): ").lower()
        if user_input in ["rock", "paper", "scissors"]:
            return user_input
        else:
            print(" Invalid input! Please choose rock, paper, or scissors.")


def determine_winner(user, computer):
   # winner dekhna through computer choice
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"


def main():
    print(" Welcome to Rock-Paper-Scissors Game! ")
    print("------------------------------------------")

    user_score = 0
    computer_score = 0

    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"\n🧍 You chose: {user_choice}")
        print(f"💻 Computer chose: {computer_choice}")

        winner = determine_winner(user_choice, computer_choice)

        if winner == "tie":
            print(" It's a tie!")
        elif winner == "user":
            print("Congrates !")
            print(" You win this round!")
            user_score += 1
        else:
            print("💻 Computer wins this round!")
            computer_score += 1

       
        print(f"\n Scoreboard:")
        print(f"You: {user_score} | Computer: {computer_score}\n")

      
        play_again = input("Do you want to play another round? (y/n): ").lower()
        if play_again != 'y':
            print("\n Final Scores:")
            print(f"You: {user_score} | Computer: {computer_score}")
            print("\nThank you for playing! ")
            break



if __name__ == "__main__":
    main()
