import random

def hangman():
    words = ['python', 'programming', 'computer', 'developer', 'keyboard']
    secret_word = random.choice(words)
    guessed_letters = []
    display_word = ["_" for _ in secret_word]
    attempts_left = 7

    print("Welcome to Hangman!")
    print(" ".join(display_word))

    while attempts_left > 0 and "_" in display_word:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    display_word[i] = guess
            print("Correct guess!")
        else:
            attempts_left -= 1
            print(f"Wrong guess! You have {attempts_left} attempts left.")

        print(" ".join(display_word))

    if "_" not in display_word:
        print(f"Congratulations! You guessed the word: {secret_word}")
    else:
        print(f"You ran out of attempts! The word was: {secret_word}")

if __name__ == "__main__":
    hangman()


