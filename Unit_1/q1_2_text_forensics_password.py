# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 1
# Question No : 1.2
# Title       : Text Forensics & Password Policy Auditor
# ===============================================================
"""Analyses a paragraph (counts, character breakdown, palindromes,
reversed words, masked email/phone preview) and scores a password
against 5 rules using string slicing and built-in string methods."""

import string

SAMPLE_TEXT = (
    "Madam Anna drove her level racer at noon. Contact us at "
    "ankush.sharma@example.com or call +91-9876543210 today! "
    "Is this the best deal? Wow, what a refreshing day."
)


def count_sentences(text):
    """Count sentence terminators (. ! ?) followed by whitespace or end of text."""
    count = 0
    for i, ch in enumerate(text):
        if ch in ".!?" and (i + 1 == len(text) or text[i + 1].isspace()):
            count += 1
    return count


def character_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, spaces, special


def mask_email(token):
    local, domain = token.split("@", 1)
    if len(local) > 2:
        masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
    else:
        masked_local = "*" * len(local)
    return masked_local + "@" + domain


def mask_phone(token):
    digits = "".join(ch for ch in token if ch.isdigit())
    return "*" * (len(digits) - 4) + digits[-4:]


def analyse_paragraph(text):
    raw_words = text.split()
    clean_words = [w.strip(string.punctuation).lower() for w in raw_words]
    clean_words = [w for w in clean_words if w]

    print("\n------ PARAGRAPH REPORT ------")
    print(f"Word count     : {len(clean_words)}")
    print(f"Sentence count : {count_sentences(text)}")

    upper, lower, digits, spaces, special = character_breakdown(text)
    print("Character breakdown:")
    print(f"  Uppercase : {upper}")
    print(f"  Lowercase : {lower}")
    print(f"  Digits    : {digits}")
    print(f"  Spaces    : {spaces}")
    print(f"  Special   : {special}")
    print(f"  Total     : {len(text)}")

    palindromes = sorted({w for w in clean_words if len(w) >= 3 and w == w[::-1]})
    print(f"Palindrome words : {palindromes if palindromes else 'None found'}")

    print(f"Each word reversed : {' '.join(w[::-1] for w in raw_words)}")
    print(f"Word order reversed: {' '.join(raw_words[::-1])}")

    print("Masked preview (email / phone):")
    found = False
    for token in raw_words:
        token = token.rstrip(".,;:!?")
        digit_count = sum(ch.isdigit() for ch in token)
        if "@" in token and not token.startswith("@") and not token.endswith("@"):
            print(f"  Email : {mask_email(token)}")
            found = True
        elif digit_count >= 10:
            print(f"  Phone : {mask_phone(token)}")
            found = True
    if not found:
        print("  No email or phone number found.")


def evaluate_password(password):
    rules = [
        ("Length >= 10", len(password) >= 10),
        ("Mixed case (upper + lower)",
         any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a symbol", any(not c.isalnum() and not c.isspace() for c in password)),
        ("No spaces", len(password) > 0 and " " not in password),
    ]
    score = sum(1 for _, passed in rules if passed)

    print("\n------ PASSWORD AUDIT ------")
    if len(password) > 2:
        preview = password[0] + "*" * (len(password) - 2) + password[-1]
    else:
        preview = "*" * len(password)
    print(f"Password preview : {preview}")
    for label, passed in rules:
        print(f"  [{'PASS' if passed else 'FAIL'}] {label}")
    if score == 5:
        rating = "STRONG"
    elif score >= 3:
        rating = "MODERATE"
    else:
        rating = "WEAK"
    print(f"Score : {score}/5  ->  {rating}")


def main():
    print("Paragraph & Password Auditor")
    text = input("Enter a paragraph (press Enter to use the sample text):\n> ").strip()
    if not text:
        text = SAMPLE_TEXT
        print(f"Using sample text:\n{text}")
    analyse_paragraph(text)

    password = input("\nEnter a password to audit: ")
    evaluate_password(password)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
