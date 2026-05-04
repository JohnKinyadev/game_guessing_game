import random


DIFFICULTIES = {
    "easy": 10,
    "medium": 7,
    "hard": 5,
}

SCORES_FILE = "scores.txt"


def choose_difficulty():
    while True:
        difficulty = input("Choose difficulty (easy, medium, hard): ").lower().strip()

        if difficulty in DIFFICULTIES:
            return difficulty, DIFFICULTIES[difficulty]

        print("Invalid difficulty. Please choose easy, medium, or hard.")


def get_guess():
    while True:
        try:
            guess = int(input("Enter your guess between 1 and 100: "))

            if 1 <= guess <= 100:
                return guess

            print("Please enter a number from 1 to 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def give_hint(secret_number):
    if secret_number % 2 == 0:
        print("Hint: The number is divisible by 2.")
    elif secret_number % 3 == 0:
        print("Hint: The number is divisible by 3.")
    elif secret_number % 5 == 0:
        print("Hint: The number is divisible by 5.")
    else:
        print("Hint: The number is not divisible by 2, 3, or 5.")


def save_score(username, score, difficulty):
    with open(SCORES_FILE, "a") as file:
        file.write(f"{username},{score},{difficulty}\n")


def show_leaderboard():
    try:
        with open(SCORES_FILE, "r") as file:
            scores = []

            for line in file:
                username, score, difficulty = line.strip().split(",")
                scores.append((username, int(score), difficulty))

        if not scores:
            print("No scores yet.")
            return

        scores.sort(key=lambda item: item[1], reverse=True)

        print("\nLeaderboard")
        print("-----------")
        for position, (username, score, difficulty) in enumerate(scores[:5], start=1):
            print(f"{position}. {username} - {score} points ({difficulty})")
    except FileNotFoundError:
        print("No leaderboard yet. Be the first to win!")


def play_game():
    print("Welcome to the Number Guessing Game!")
    show_leaderboard()

    username = input("\nEnter your username: ").strip()
    if not username:
        username = "Player"

    difficulty, max_attempts = choose_difficulty()
    secret_number = random.randint(1, 100)
    attempts = 0

    print(f"\nI have chosen a number between 1 and 100.")
    print(f"You have {max_attempts} guesses. Good luck!\n")

    while attempts < max_attempts:
        guess = get_guess()
        attempts += 1
        remaining_guesses = max_attempts - attempts

        if guess == secret_number:
            score = remaining_guesses + 1
            print(f"Correct! You guessed the number in {attempts} attempt(s).")
            print(f"Your score is {score}.")
            save_score(username, score, difficulty)
            break

        if guess > secret_number:
            print("Too High")
        else:
            print("Too Low")

        print(f"Remaining guesses: {remaining_guesses}")

        if attempts == 3 and remaining_guesses > 0:
            give_hint(secret_number)
    else:
        print(f"\nGame over! The correct number was {secret_number}.")

    print()
    show_leaderboard()


if __name__ == "__main__":
    play_game()
