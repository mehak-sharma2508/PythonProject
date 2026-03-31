import random

# Dictionary storing words by level (improved)
words = {
    "easy": [
        "cat", "dog", "sun", "pen", "hat", "cup",
        "book", "tree", "milk", "fish"
    ],

    "medium": [
        "apple", "chair", "table", "plant", "phone",
        "glass", "shirt", "bread", "water", "light"
    ],

    "hard": [
        "python", "jumble", "program", "keyboard", "developer",
        "algorithm", "function", "variable", "compiler", "debugging"
    ]
}

print("----- WORD JUMBLE GAME -----")

level = input("Choose level (easy / medium / hard): ").lower()

if level not in words:
    print("Invalid level!")
else:
    rounds = 3
    score = 0

    for i in range(rounds):
        print("\nRound", i + 1)

        word = random.choice(words[level])
        jumbled = ''.join(random.sample(word, len(word)))

        print("Jumbled word:", jumbled)

        attempts = 3

        while attempts > 0:
            guess = input("Enter your guess: ")

            if guess.lower() == word:
                print("Correct! Well done")
                score += 1
                break
            else:
                attempts -= 1
                print("Wrong! Attempts left:", attempts)

        if attempts == 0:
            print("The correct word was:", word)

    print("\nGame Over")
    print("Your score:", score, "/", rounds)