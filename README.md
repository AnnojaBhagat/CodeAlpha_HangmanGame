Hangman Game in Python

A simple command-line Hangman game built using Python. The player has to guess a randomly selected word one letter at a time before running out of attempts.

Description

This project is a text-based Hangman game where the user tries to guess a hidden word by entering one letter at a time. The game tracks correct and incorrect guesses and ends when the player either guesses the word correctly or exhausts all available attempts.

Features
Random word selection from a predefined list
Letter-by-letter guessing
Input validation
Tracks previously guessed letters
Maximum of 6 incorrect attempts
Win and lose conditions
Technologies Used
Python 3
Random Module
How to Run
Clone the repository:
git clone https://github.com/your-username/hangman-game.git
Navigate to the project folder:
cd hangman-game
Run the program:
python hangman_game.py
How to Play
The game randomly selects a word.
Enter one letter at a time.
Correct guesses reveal letters in the word.
Incorrect guesses reduce the remaining attempts.
Guess the entire word before running out of attempts to win.
Project Structure
hangman-game/
│
├── hangman_game.py
└── README.md
Sample Output
Welcome to Hangman!
Guess the word one letter at a time.

Word: _ _ _ _ _ _
Wrong guesses left: 6
Letters guessed: []

Enter a letter: a
Good guess!
Future Enhancements
Add difficulty levels
Increase the word database
Add ASCII Hangman graphics
Implement score tracking
Develop a graphical user interface using Tkinter
Author

Annoja Bhagat

B.Tech Computer Science Engineering Student

License

This project is open source and available for educational and learning purposes.
