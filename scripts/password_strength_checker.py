
import re
import argparse
import getpass


COMMON_PASSWORDS = {
    "password",
    "password123",
    "12345678",
    "qwerty123",
    "admin123",
    "welcome123",
}


RULES = [
    (r".{12,}", "Use at least 12 characters."),
    (r"[a-z]", "Add at least one lowercase letter."),
    (r"[A-Z]", "Add at least one uppercase letter."),
    (r"\d", "Add at least one digit."),
    (r"[^a-zA-Z0-9]", "Add at least one special symbol."),
]


COMMON_SEQUENCE_PATTERN = re.compile(
    r"(?:1234|abcd|qwerty)",
    re.IGNORECASE
)


def check_password(password):
    score = 0
    missing = []

    for pattern, message in RULES:
        if re.search(pattern, password):
            score += 1
        else:
            missing.append(message)

    if COMMON_SEQUENCE_PATTERN.search(password):
        score = max(0, score - 1)
        missing.append("Avoid common sequences like 1234, abcd, or qwerty.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        missing.append("Avoid commonly used passwords.")

    if score <= 2:
        verdict = "Weak"
    elif score <= 4:
        verdict = "Fair"
    else:
        verdict = "Strong"

    return score, verdict, missing


def main():
    parser = argparse.ArgumentParser(
        description="Check the strength of a password."
    )
    parser.add_argument(
        "password",
        nargs="?",
        help="Password to check (interactive input is preferred)."
    )

    args = parser.parse_args()

    password = args.password

    if password is None:
        password = getpass.getpass("Enter your password: ")

    score, verdict, missing = check_password(password)

    print(f"\nPassword Strength: {score}/5")
    print(f"Verdict: {verdict}")

    if missing:
        print("\nSuggestions:")
        for item in missing:
            print(f"- {item}")
    else:
        print("\nNo missing rules!")

    # This is heuristic feedback, not a security guarantee.


if __name__ == "__main__":
    assert check_password("abc")[0] <= 2
    assert check_password("T9!vK2#mP8@qL5")[0] >= 4

    main()
