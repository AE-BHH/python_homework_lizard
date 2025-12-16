def make_hangman(secret_word):
    secret_word = secret_word.lower()
    guesses = []

    def hangman_closure(letter):
        letter = letter.lower()

        if letter not in guesses:
            guesses.append(letter)

        guessed = "".join(c if c in guesses else "_" for c in secret_word)
        print(guessed)

        return all(c in guesses for c in secret_word)

    return hangman_closure


secret = input("Enter your secret word: ")
play = make_hangman(secret)

while True:
    g = input("Guess: ")
    if play(g):
        print(f"You guessed the secret word '{secret}'")
        break
