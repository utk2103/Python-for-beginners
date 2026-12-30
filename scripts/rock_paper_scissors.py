
import random

def get_winner(player, computer):
    if player == computer:
        return "draw"
    if beats[player] == computer:
        return "win"
    return "lose"


def play_game():
    choices = ("rock", "paper", "scissors")
    global beats

    beats = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    player_score = 0
    computer_score = 0
    draws = 0

    print("\nRock Paper Scissors Game!")
    print("Enter rock, paper, scissors or r, p, s.")
    print("Enter q to quit.\n")

    shortcuts = {
        "r": "rock",
        "p": "paper",
        "s": "scissors"
    }

    try:
        while True:
            player = input("Your choice: ").lower().strip()

            if player == "q":
                break

            player = shortcuts.get(player, player)

            if player not in choices:
                print("Invalid choice! Try again.\n")
                continue

            computer = random.choice(choices)

            print(f"Computer chose: {computer}")

            result = get_winner(player, computer)

            if result == "win":
                player_score += 1
                print("You win this round!")
            elif result == "lose":
                computer_score += 1
                print("Computer wins this round!")
            else:
                draws += 1
                print("It's a draw!")

            print(
                f"Score: You {player_score} - "
                f"Computer {computer_score} | Draws: {draws}\n"
            )

    except KeyboardInterrupt:
        print("\nGame interrupted!")

    print("\nFinal Score")
    print(f"You: {player_score}")
    print(f"Computer: {computer_score}")
    print(f"Draws: {draws}")
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()
