import random

def word_rescue_game():
    # List of words to choose from
    words = ['python', 'developer', 'coding', 'challenge', 'computer', 'science']
    
    # Randomly select a word
    secret_word = random.choice(words)
    
    # Create a list of underscores to represent the unguessed letters
    guessed_letters = ["_" for _ in secret_word]
    
    attempts = 6
    guessed_chars = set()

    print("Welcome to the Word Rescue Game!")
    print(f"The word has {len(secret_word)} letters.")

    # Main game loop
    while attempts > 0 and "_" in guessed_letters:
        print("\nWord: ", " ".join(guessed_letters))
        print(f"Attempts left: {attempts}")
        print(f"Guessed characters: {', '.join(sorted(list(guessed_chars)))}")

        guess = input("Guess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_chars:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
        
        guessed_chars.add(guess)

        # Check if the guessed letter is in the secret word
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    guessed_letters[i] = guess
        else:
            attempts -= 1
            print(f"Incorrect! '{guess}' is not in the word.")
            
    # Game over conditions
    print("\n--- Game Over ---")
    if "_" not in guessed_letters:
        print(f"Congrats! You found the word: *{secret_word}*")
    else:
        print(f"You ran out of attempts. The word was: *{secret_word}*")

    if _name_ == "_main_":

    word_rescue_game()