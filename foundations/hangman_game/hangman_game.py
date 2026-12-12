import random
from words import word_categories

hangman_art = {
    0: ("   ",
        "   ",
        "   "),
    1: (" o ",
        "   ",
        "   "),
    2: (" o ",
        " | ",
        "   "),
    3: (" o ",
        "/| ",
        "   "),
    4: (" o ",
        "/|\\",
        "   "),
    5: (" o ",
        "/|\\",
        "/  "),
    6: (" o ",
        "/|\\",
        "/ \\")
}


def display_man(wrong_guesses):
    print("______")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("______")


def display_hint(hint):
    print("Word: " + " ".join(hint))


def display_status(wrong_guesses, max_guesses, guessed_letters):
    remaining = max_guesses - wrong_guesses
    sorted_guesses = ", ".join(sorted(guessed_letters)) if guessed_letters else "None"
    print(f"Lives left: {remaining} | Guessed: [{sorted_guesses}]")


def choose_category():
    categories = list(word_categories.keys())
    print("\nAvailable Categories:")
    for idx, name in enumerate(categories, start=1):
        print(f"  {idx}. {name}")
    print(f"  {len(categories) + 1}. Random Category")

    while True:
        choice = input("Choose a category number: ").strip()
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(categories):
                selected = categories[num - 1]
                return selected, word_categories[selected]
            elif num == len(categories) + 1:
                selected = random.choice(categories)
                return selected, word_categories[selected]
        print("Invalid choice! Please enter a valid category number.")


def play_round():
    category_name, word_pool = choose_category()
    answer = random.choice(word_pool)
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    max_guesses = len(hangman_art) - 1
    guessed_letters = set()

    print(f"\nCategory: {category_name} ({len(answer)} letters)")

    while True:
        display_man(wrong_guesses)
        display_hint(hint)
        display_status(wrong_guesses, max_guesses, guessed_letters)

        guess = input("\nEnter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single letter (a-z).\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i, letter in enumerate(answer):
                if letter == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1
            print(f"Wrong! '{guess}' is not in the word.\n")

        if "_" not in hint:
            display_man(wrong_guesses)
            print("Word: " + " ".join(answer))
            print("YOU WIN!")
            return True

        if wrong_guesses >= max_guesses:
            display_man(wrong_guesses)
            print("Word: " + " ".join(answer))
            print("YOU LOSE!")
            return False


def main():
    wins = 0
    losses = 0

    print("=== WELCOME TO HANGMAN ===")
    while True:
        if play_round():
            wins += 1
        else:
            losses += 1

        print(f"\nScoreboard — Wins: {wins} | Losses: {losses}")
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()