
import re


def load_common_passwords():
    try:
        with open("common_passwords.txt", "r") as file:
            return {line.strip().lower() for line in file if line.strip()}
    except FileNotFoundError:
        return set()


def analyze_password(password):

    score = 0
    suggestions = []
    common_passwords = load_common_passwords()

    # 1. Empty password validation
    if not password:
        return 0, "INVALID", ["Password cannot be empty."]

    # 2. Minimum length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # 3. Recommended length check
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use 12 or more characters for better security.")

    # 4. Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # 5. Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # 6. Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # 7. Special character check
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    # 8. Common password detection
    if password.lower() in common_passwords:
        score = 0
        suggestions.append(
            "This is a commonly used password. Choose a unique one."
        )

    # 9. Repeated character detection
    if re.search(r"(.)\1{3,}", password):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid repeating the same character multiple times."
        )

    # 10. Sequential pattern detection
    sequences = [
        "123456", "234567", "345678",
        "abcdef", "bcdefg", "qwerty"
    ]

    if any(seq in password.lower() for seq in sequences):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid predictable sequential keyboard or number patterns."
        )

    # Determine strength
    if password.lower() in common_passwords:
        strength = "WEAK"

    elif score <= 2:
        strength = "WEAK"

    elif any(seq in password.lower() for seq in sequences):
        strength = "MEDIUM"

    elif score <= 4:
        strength = "MEDIUM"

    else:
        strength = "STRONG"

    return score, strength, suggestions


def display_result(score, strength, suggestions):

    print("\n--- PASSWORD ANALYSIS ---")
    print(f"Strength: {strength}")
    print(f"Score: {score}/6")

    # Visual strength indicator
    filled = "█" * score
    empty = "░" * (6 - score)

    print(f"Strength Meter: [{filled}{empty}]")

    if suggestions:
        print("\nSuggestions to improve your password:")
        for suggestion in suggestions:
            print("- " + suggestion)
    else:
        print("\nYour password passed all basic checks!")


def main():

    print("=" * 45)
    print("       PASSWORD STRENGTH ANALYZER")
    print("=" * 45)

    password = input("Enter your password: ")

    score, strength, suggestions = analyze_password(password)

    display_result(score, strength, suggestions)

    print("\n" + "=" * 45)


if __name__ == "__main__":
    main()
