# password_checker.py
import random
import string
from common_passwords import COMMON_PASSWORDS


def suggest_strong_password(length=14):
    """Generate a random strong password containing all character types."""
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    symbol = random.choice("!@#$%^&*")
    rest = ''.join(
        random.choice(string.ascii_letters + string.digits + "!@#$%^&*")
        for _ in range(length - 4)
    )
    chars = list(upper + lower + digit + symbol + rest)
    random.shuffle(chars)
    return ''.join(chars)


def check_password(password):
    """Analyze a password and return strength, score, issues, suggestions."""
    score = 0
    issues = []
    suggestions = []

    # 1. Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        issues.append("Too short (minimum 8 characters)")
        suggestions.append("Use at least 8 characters - ideally 12 or more")

    # 2. Uppercase
    if any(c.isupper() for c in password):
        score += 1
    else:
        issues.append("No uppercase letter")
        suggestions.append("Add at least one uppercase letter (A-Z)")

    # 3. Lowercase
    if any(c.islower() for c in password):
        score += 1
    else:
        issues.append("No lowercase letter")
        suggestions.append("Add at least one lowercase letter (a-z)")

    # 4. Digit
    if any(c.isdigit() for c in password):
        score += 1
    else:
        issues.append("No number")
        suggestions.append("Add at least one number (0-9)")

    # 5. Symbol
    if any(not c.isalnum() for c in password):
        score += 1
    else:
        issues.append("No symbol")
        suggestions.append("Add at least one symbol (!@#$%^&*)")

    # 6. Common password check
    if password.lower() in COMMON_PASSWORDS:
        issues.append("This is a very common password - attackers try it first")
        suggestions.append("Avoid common words like 'password' or '123456'")
        score = 0

    # Very short passwords are always weak, regardless of character variety
    if len(password) < 8:
        score = min(score, 2)

    # Strength label (max possible score = 6)
    if score >= 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return {
        "strength": strength,
        "score": score,
        "issues": issues,
        "suggestions": suggestions,
    }


def show_result(password, result):
    """Print the analysis in a readable format."""
    print()
    print(f"  Strength : {result['strength']} ({result['score']}/6)")
    print(f"  Length   : {len(password)} characters")

    if result["issues"]:
        print("\n  Issues found:")
        for issue in result["issues"]:
            print(f"    x {issue}")
    else:
        print("\n  OK: No issues - excellent password!")

    if result["suggestions"]:
        print("\n  Suggestions:")
        for s in result["suggestions"]:
            print(f"    -> {s}")

    if result["strength"] != "STRONG":
        print(f"\n  Try this instead: {suggest_strong_password()}")
    print()


def main():
    print("=" * 52)
    print("   PASSWORD STRENGTH CHECKER")
    print("   Type 'quit' to exit")
    print("=" * 52)

    while True:
        password = input("Enter a password to check: ")

        if password.lower() == "quit":
            print("\nGoodbye!")
            break

        if not password:
            print("  Please enter a password.\n")
            continue

        result = check_password(password)
        show_result(password, result)


if __name__ == "__main__":
    main()