import random

word_bank = [
    ("basketball", "LeBron James is the best _____ player."),
    ("football", "I love _____, even though I can't kick a ball."),
    ("climbing", "I'm not afraid of heights, so I always do _____."),
    ("athletics", "Track and Field."),
    ("tennis", "I have a _____ match at Wimbledon."),
    ("netball", "A _____ court is divided into thirds."),
    ("boxing", "Muhammed Ali and Mike Tyson"),
    ("swimming", "Michael Phelps"),
    ("rugby", "Six Nations")
]

word, hint = random.choice(word_bank)

letters = list(word)
random.shuffle(letters)
scrambled_word = "".join(letters).upper()

print(f"Scrambled: {scrambled_word}")

guess = input("Type a guess, (type 'skip' to skip the word or type 'hint' to get a hint): ").strip().lower()

if guess == "hint":
    print()
    print(f"Hint: {hint}")
    print()
    guess = input("Type a guess (or type 'skip'): ").strip().lower()

if guess == "skip":
    print(f"Skipped! The word was '{word}'.")
elif guess == word:
    print("✅ Correct!")
else:
    print(f"❌ Sorry, the word was '{word}'.")
