import random
import json
import os

# --- Word lists by difficulty ---
words = {
    4: ["frog","drum","glow","clam","prey","born","dust","flip","gust","mesh",
        "volt","brew","clap","dusk","firm","gulf","hymn","iris","jest","knot"],
    5: ["apple","grape","chair","table","stone","plant","light","bread","crane","flame",
        "blaze","crimp","dwarf","expel","frost","groan","hinge","joust","kneel","lunar"],
    6: ["bridge","candle","frozen","jungle","muffin","oyster","parcel","quartz","rafter","saddle",
        "tangle","unfold","vortex","walrus","xyster","yellow","zipper","absurd","blight","clamor"]
}

SAVE_FILE = "wordle_stats.json"

def load_stats():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    return {"wins": 0, "losses": 0, "streak": 0, "best_streak": 0}

def save_stats(stats):
    with open(SAVE_FILE, "w") as f:
        json.dump(stats, f)

def show_stats(stats):
    print("\n--- Your Stats ---")
    print(f"  Wins:        {stats['wins']}")
    print(f"  Losses:      {stats['losses']}")
    print(f"  Streak:      {stats['streak']}")
    print(f"  Best Streak: {stats['best_streak']}")
    print("------------------\n")

def choose_difficulty():
    print("\nSelect difficulty:")
    print("  1 — Easy   (4 letters)")
    print("  2 — Medium (5 letters)")
    print("  3 — Hard   (6 letters)")
    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice == "1":
            return 4
        elif choice == "2":
            return 5
        elif choice == "3":
            return 6
        else:
            print("Please enter 1, 2, or 3.")

def play_game(stats):
    length = choose_difficulty()
    secret = random.choice(words[length])
    guesses_left = 6

    print(f"\nWordle — {length} letter word, {guesses_left} guesses")
    print("🟩 = correct  🟨 = wrong position  ⬜ = not in word\n")

    guess = ""
    while guesses_left > 0:
        guess = input("Enter guess: ").lower().strip()

        if len(guess) != length:
            print(f"Word must be {length} letters.")
            continue

        result = []
        for i in range(length):
            if guess[i] == secret[i]:
                result.append("🟩")
            elif guess[i] in secret:
                result.append("🟨")
            else:
                result.append("⬜")

        print("".join(result))

        if guess == secret:
            print(f"\n🎉 You got it in {6 - guesses_left + 1} guess(es)!")
            stats["wins"] += 1
            stats["streak"] += 1
            if stats["streak"] > stats["best_streak"]:
                stats["best_streak"] = stats["streak"]
            save_stats(stats)
            show_stats(stats)
            return

        guesses_left -= 1
        if guesses_left > 0:
            print(f"Guesses left: {guesses_left}\n")

    print(f"\n❌ Out of guesses! The word was: {secret}")
    stats["losses"] += 1
    stats["streak"] = 0
    save_stats(stats)
    show_stats(stats)

def main():
    stats = load_stats()
    print("=== Wordle ===")
    show_stats(stats)

    while True:
        play_game(stats)
        again = input("Play again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()