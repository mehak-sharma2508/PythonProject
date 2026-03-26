import random

# Word list
words = ["python", "jumble", "challenge", "program", "developer", "function"]

# Random word selection
word = random.choice(words)

# Jumble the word
jumbled = list(word)
random.shuffle(jumbled)
jumbled_word = ''.join(jumbled)

print("Welcome to the Word Jumble Game!")
print("Unscramble the letters to form a correct word.")
print("Jumbled word:", jumbled_word)

# User attempts
attempts = 3
while attempts > 0:
    guess = input("Your guess: ").lower()
    if guess == word:
        print("Congratulations! You guessed it right!")
        break
    else:
        attempts -= 1
        print(f"Wrong! Attempts left: {attempts}")
        if attempts == 0:
            print("Sorry! You've run out of attempts.")
            print("The correct word was:", word)