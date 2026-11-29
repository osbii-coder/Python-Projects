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
    ("rugby", "Six Nations"),
    ("badminton", "shuttlecock"),
    ("cricket", "wicket"),
    ("rounders", "A batting and fielding game."),
    ("volleyball", "Haikyu"),
    ("golf", "Hole in one!"),
    ("gymnastics", "Simone Biles"),
    ("surfing", "Riding the waves on a board."),
    ("cycling", "Tour de France"),
    ("hockey", "Puck and ice."),
    ("skateboarding", "Doing kickflips at the skatepark."),
    ("skiing", "Slashing down the snowy mountains.")
]

print("~" * 40)
print()
print("   Welcome to Jargon Jumble!")
print("   A Sports-Themed Word Scramble Game")
print()
print("~" * 40)

print()
ROUNDS = int(input("Enter the number of rounds: "))
print()

round_num = 1
used = []
score = 0

while round_num <= ROUNDS:
  
    word, hint = random.choice(word_bank)

    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))

    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print(f"Round {round_num}")
    print()
    print(f"Scrambled: {scrambled_word}")
    print()

    guess = input("Guess the word (or type 'hint' / 'skip' / 'quit'): ").strip().lower()

    if guess == "hint":
        print()
        print(f"Hint: {hint}")
        print()
        guess = input("Your guess (or 'skip' / 'quit'): ").strip().lower()

    if guess == "quit":
        print("Thanks for playing!")
        break
    elif guess == "skip":
        print(f"Skipped! The word was '{word}'.")
    elif guess == word:
        print("✅  Correct!")
        score += 1
    else:
        print(f"❌ Sorry, the word was '{word}'.")

    round_num += 1

print()        
print(f"Final score: {score}/{ROUNDS}")
print()

if score == ROUNDS:
    print("Perfect!")
elif score == ROUNDS - 2:
    print("Nearly perfect!")
elif score == ROUNDS // 2:
    print("Good effort!")
else:
    print("Try again. Do you know what a sport is???")
