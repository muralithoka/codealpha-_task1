import random

# List of predefined words
words = ["apple", "tiger", "house", "table", "river"]

# Select a random word
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("=== Welcome to Hangman Game ===")

while incorrect_guesses < max_guesses:
    # Display the word with guessed letters
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if player has guessed the word
    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_guesses - incorrect_guesses)

# If player loses
if incorrect_guesses == max_guesses:
    print("\n❌ Game Over!")
    print("The correct word was:", word)