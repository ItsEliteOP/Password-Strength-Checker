# PASSWORD STRENGTH CHECKER

# The user types a password. The program gives a score out of 6,
# says WEAK / MEDIUM / STRONG, and gives tips to improve it.

common_passwords = [
    "123456", "12345678", "123456789", "password", "password123",
    "qwerty", "qwerty123", "abc123", "admin", "admin123", "welcome",
    "iloveyou", "111111", "000000", "letmein", "dragon", "monkey",
    "football", "sunshine", "baseball"
]

special_characters = "@#$%&*!?_-+="


def check_length(password):
    """Give points for password length."""
    points = 0

    if len(password) >= 8:
        points = points + 1

    if len(password) >= 12:
        points = points + 1

    return points


def check_characters(password):
    has_uppercase = False
    has_lowercase = False
    has_digit = False
    has_special = False

    for character in password:
        if character.isupper():
            has_uppercase = True
        elif character.islower():
            has_lowercase = True
        elif character.isdigit():
            has_digit = True
        elif character in special_characters:
            has_special = True

    points = 0

    if has_uppercase:
        points = points + 1

    if has_lowercase:
        points = points + 1

    if has_digit:
        points = points + 1

    if has_special:
        points = points + 1

    return points, has_uppercase, has_lowercase, has_digit, has_special


def is_common(password):
    lower = password.lower()

    # 1. the password itself (PASSWORD -> password)
    if lower in common_passwords:
        return True

    # 2. without digits or symbols at the end (Welcome1 -> welcome)
    if lower.rstrip("0123456789!@#$") in common_passwords:
        return True

    # 3. with look-alike symbols changed (P@ssw0rd -> password)
    changed = lower.replace("@", "a").replace("0", "o").replace("$", "s")
    if changed in common_passwords:
        return True

    return False


def calculate_score(length_points, character_points):
    """Total score out of 6."""
    return length_points + character_points


def get_strength(password, score):
    """Decide WEAK, MEDIUM or STRONG."""
    if is_common(password):
        return "WEAK"
    if len(password) < 8:
        return "WEAK"
    if score <= 2:
        return "WEAK"
    elif score <= 4:
        return "MEDIUM"
    else:
        return "STRONG"


def give_suggestions(password, has_uppercase, has_lowercase,
                     has_digit, has_special):
    """Print tips for improving the password."""
    print("\nSuggestions:")
    given = False

    if len(password) < 8:
        print("- Use at least 8 characters.")
        given = True
    elif len(password) < 12:
        print("- Try using at least 12 characters for an extra point.")
        given = True

    if not has_uppercase:
        print("- Add at least one uppercase letter (A-Z).")
        given = True
    if not has_lowercase:
        print("- Add at least one lowercase letter (a-z).")
        given = True
    if not has_digit:
        print("- Add at least one number (0-9).")
        given = True
    if not has_special:
        print("- Add a special character such as @, #, $ or !.")
        given = True

    if not given:
        print("- Your password meets all the project checks.")


def show_summary(scores, strengths):
    """Show a summary of all passwords checked in this run."""
    total = len(strengths)
    print("\n========== SUMMARY ==========")


    print("Passwords checked :", total)
    print("Average score     : %.2f / 6" % (sum(scores) / total))

    for label in ["WEAK", "MEDIUM", "STRONG"]:
        count = strengths.count(label)
        percent = count * 100 / total
        print(label.ljust(7), str(count).rjust(2), "(%5.1f%%)" % percent,
              "#" * count)
    print("=============================")


def main():
    print("===================================")
    print("       PASSWORD STRENGTH CHECKER")
    print("===================================")

    scores = []        # score of every password checked
    strengths = []     # strength of every password checked

    while True:
        password = input("\nEnter your password: ")

        if password == "":
            print("Error: the password cannot be empty.")
            continue

        length_points = check_length(password)
        result = check_characters(password)
        character_points = result[0]
        has_uppercase = result[1]
        has_lowercase = result[2]
        has_digit = result[3]
        has_special = result[4]

        score = calculate_score(length_points, character_points)
        strength = get_strength(password, score)

        scores.append(score)
        strengths.append(strength)

        if is_common(password):
            print("\nPassword Strength: WEAK")
            print("Reason: This is a common password (or a common password")
            print("        with small changes). Choose a harder one.")
        else:
            print("\nPassword Score:", score, "/ 6")
            print("Password Strength:", strength)
            give_suggestions(password, has_uppercase, has_lowercase,
                             has_digit, has_special)

        choice = input("\nDo you want to check another password? (yes/no): ")
        if choice.lower() != "yes":
            break

    show_summary(scores, strengths)
    print("\nThank you for using Password Strength Checker!")


# Start the program
main()
