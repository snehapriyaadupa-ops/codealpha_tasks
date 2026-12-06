# CodeAlpha Python Programming Internship - Task 1
# Hangman Game

import random

WORDS = ["python", "computer", "coding", "student", "program"]

def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect_guesses = 6

    print("Welcome to Hangman!")
    print("Guess the word one letter at a time.")

    while incorrect_guesses < max_incorrect_guesses:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Incorrect guesses left:", max_incorrect_guesses - incorrect_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You guessed the word:", secret_word)
            return

        guess = input("Enter one letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in secret_word:
            incorrect_guesses += 1
            print("Wrong guess!")

    print("\nGame over! The word was:", secret_word)


if __name__ == "__main__":
    play_game()
