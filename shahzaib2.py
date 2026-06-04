import random
import math
from collections import Counter

# -------------------------------
# KNOWLEDGE BASE
# -------------------------------
WORDS_DB = {
    "animal": ["tiger", "elephant", "giraffe", "dolphin"],
    "fruit": ["apple", "banana", "mango", "orange"],
    "country": ["pakistan", "canada", "germany", "brazil"]
}

# -------------------------------
# NAIVE BAYES MODEL (LETTER PREDICTION)
# -------------------------------
def train_naive_bayes(words):
    letter_freq = Counter()
    total_letters = 0

    for word in words:
        for letter in word:
            letter_freq[letter] += 1
            total_letters += 1

    probabilities = {}
    for letter in letter_freq:
        probabilities[letter] = letter_freq[letter] / total_letters

    return probabilities

def predict_letter_nb(probabilities, guessed_letters):
    candidates = {k: v for k, v in probabilities.items() if k not in guessed_letters}
    return max(candidates, key=candidates.get)

# -------------------------------
# KNN FOR HINT DECISION
# -------------------------------
def knn_hint(attempts_left):
    # Feature: attempts_left
    data = [
        (1, "vowel"),
        (2, "last_letter"),
        (3, "first_letter"),
        (4, "length")
    ]

    distances = []
    for d in data:
        distances.append((abs(attempts_left - d[0]), d[1]))

    distances.sort()
    return distances[0][1]

# -------------------------------
# GAME ENGINE
# -------------------------------
def word_rescue_game():
    category = random.choice(list(WORDS_DB.keys()))
    secret_word = random.choice(WORDS_DB[category])

    nb_model = train_naive_bayes(WORDS_DB[category])

    guessed_letters = []
    attempts = 6

    print("\n🎮 WORD RESCUE GAME (AI BASED)")
    print("🤖 AI Category:", category.upper())
    print("🤖 Word Length:", len(secret_word))
    print("_ " * len(secret_word))

    while attempts > 0:
        choice = input("\n1. Guess letter\n2. Ask AI Hint\nChoose: ")

        if choice == "1":
            guess = input("Enter letter: ").lower()

            if guess in guessed_letters:
                print("⚠ Already guessed!")
                continue

            guessed_letters.append(guess)

            if guess in secret_word:
                print("✅ Correct!")
            else:
                attempts -= 1
                print("❌ Wrong! Attempts left:", attempts)

        elif choice == "2":
            hint_type = knn_hint(attempts)

            if hint_type == "first_letter":
                print("🤖 AI Hint (KNN): First letter is", secret_word[0])
            elif hint_type == "last_letter":
                print("🤖 AI Hint (KNN): Last letter is", secret_word[-1])
            elif hint_type == "vowel":
                vowels = [v for v in "aeiou" if v in secret_word]
                if vowels:
                    print("🤖 AI Hint (KNN): Word contains vowel", vowels[0])
            else:
                print("🤖 AI Hint (KNN): Word length is", len(secret_word))

            # Naive Bayes Letter Suggestion
            ai_letter = predict_letter_nb(nb_model, guessed_letters)
            print("🤖 AI Suggestion (Naive Bayes): Try letter →", ai_letter.upper())

        # Display word
        display = ""
        for l in secret_word:
            display += l + " " if l in guessed_letters else "_ "
        print(display)

        if "_" not in display:
            print("\n🎉 WORD RESCUED SUCCESSFULLY!")
            print("🏆 Word:", secret_word.upper())
            return

    print("\n💀 GAME OVER!")
    print("🤖 AI reveals word:", secret_word.upper())

# -------------------------------
# START GAME
# -------------------------------
word_rescue_game()