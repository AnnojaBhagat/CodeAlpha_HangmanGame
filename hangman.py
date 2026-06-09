import random


words = ["planet", "camera", "window", "school", "garden"]
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

while wrong_guesses < max_wrong_guesses:
    shown_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            shown_word += letter + " "
        else:
            shown_word += "_ "

    print("\nWord:", shown_word)
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)
    print("Letters guessed:", guessed_letters)

    if "_" not in shown_word:
        print("\nYou won! The word was", secret_word)
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter only.")
    elif guess in guessed_letters:
        print("You already guessed that letter.")
    else:
        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess.")

if wrong_guesses == max_wrong_guesses:
    print("\nYou lost! The word was", secret_word)
