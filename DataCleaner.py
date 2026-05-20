import random
import statistics

def generate_dataset(size=10, difficulty="easy"):
    """Generate a dataset with one or more outliers depending on difficulty."""
    base = [random.randint(10, 20) for _ in range(size)]

    if difficulty == "easy":
        outliers = [random.randint(40, 60)]
    elif difficulty == "medium":
        outliers = [random.randint(60, 90)]
    else:  # hard
        outliers = [random.randint(25, 35), random.randint(60, 100)]

    data = base + outliers
    random.shuffle(data)
    return data, outliers

def detect_zscore(data, threshold=2.5):
    """Return outliers using Z-score method."""
    mean = statistics.mean(data)
    stdev = statistics.stdev(data)
    return [x for x in data if abs((x - mean) / stdev) > threshold]

def detect_iqr(data):
    """Return outliers using IQR method."""
    sorted_data = sorted(data)
    q1 = statistics.median(sorted_data[:len(sorted_data)//2])
    q3 = statistics.median(sorted_data[len(sorted_data)//2:])
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return [x for x in data if x < lower or x > upper]

def play_round(round_num, difficulty):
    print(f"\n🔎 ROUND {round_num} — Difficulty: {difficulty.capitalize()}")
    data, true_outliers = generate_dataset(difficulty=difficulty)

    print("Dataset:", data)
    print("How many outliers do you think there are?")
    guess_count = int(input("> "))

    print("Enter the outliers you found (one by one):")
    guesses = []
    for _ in range(guess_count):
        guesses.append(int(input("> ")))

    z_detected = detect_zscore(data)
    iqr_detected = detect_iqr(data)

    print("\n📌 True outliers:", true_outliers)
    print("🤖 Z-score detected:", z_detected)
    print("📐 IQR detected:", iqr_detected)

    correct = set(guesses) == set(true_outliers)

    if correct:
        print("✔ Correct! You identified all outliers.")
        return 1
    else:
        print("✘ Incorrect. Keep practicing.")
        return 0

def play_game():
    print("📊 WELCOME TO ADVANCED DATA CLEANER (NO PLOTTING EDITION)")
    print("Identify outliers using your intuition and compare with statistical methods.\n")

    difficulty = input("Choose difficulty (easy / medium / hard): ").strip().lower()
    if difficulty not in ["easy", "medium", "hard"]:
        difficulty = "easy"

    rounds = 3
    score = 0

    for r in range(1, rounds + 1):
        score += play_round(r, difficulty)

    print("\n🏁 GAME OVER")
    print(f"Your score: {score}/{rounds}")

    if score == rounds:
        print("🎉 Excellent! You have strong data-cleaning intuition.")
    elif score >= rounds // 2:
        print("👍 Good job! You're improving.")
    else:
        print("📘 Keep practicing — data cleaning is a real skill.")

if __name__ == "__main__":
    play_game()
