# Text Forensics & Password Policy Auditor

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter your candidate password: ")

print("\n===== TEXT FORENSICS REPORT =====")

# 1. Word Count
words = paragraph.split()
print("Total Words:", len(words))

# 2. Sentence Count
sentences = 0

for ch in paragraph:
    if ch == '.' or ch == '!' or ch == '?':
        sentences += 1

print("Total Sentences:", sentences)

# 3. Character Breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:

    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n===== CHARACTER BREAKDOWN =====")
print("Uppercase Characters:", uppercase)
print("Lowercase Characters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 4. Palindrome Words
palindromes = []

for word in words:

    clean = ""

    for ch in word:
        if ch.isalnum():
            clean += ch.lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)

print("\nPalindrome Words:", palindromes)

# 5. Reverse Each Word
reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print("Reversed Words:", " ".join(reversed_words))

# 6. Mask Email and Phone Number
masked_text = paragraph

for word in words:

    if "@" in word and "." in word:
        email = word.strip(".,!?")

        if "@" in email:
            parts = email.split("@")
            username = parts[0]

            if len(username) > 1:
                masked_email = username[0] + "*" * (len(username) - 1)
                masked_text = masked_text.replace(
                    email, masked_email + "@" + parts[1]
                )

    # Mask 10-digit phone numbers
    clean_phone = word.strip(".,!?")

    if clean_phone.isdigit() and len(clean_phone) == 10:
        masked_phone = "*" * 6 + clean_phone[-4:]
        masked_text = masked_text.replace(
            clean_phone, masked_phone
        )

print("\n===== MASKED PREVIEW =====")
print(masked_text)

# 7. Password Security Audit
print("\n===== PASSWORD SECURITY AUDIT =====")

score = 0

# Rule 1: Length at least 10
if len(password) >= 10:
    print("Length >= 10: PASS")
    score += 1
else:
    print("Length >= 10: FAIL")

# Rule 2: Mixed uppercase and lowercase
has_upper = False
has_lower = False

for ch in password:
    if ch.isupper():
        has_upper = True
    if ch.islower():
        has_lower = True

if has_upper and has_lower:
    print("Mixed Case: PASS")
    score += 1
else:
    print("Mixed Case: FAIL")

# Rule 3: Contains a digit
has_digit = False

for ch in password:
    if ch.isdigit():
        has_digit = True

if has_digit:
    print("Contains Digit: PASS")
    score += 1
else:
    print("Contains Digit: FAIL")

# Rule 4: Contains a special symbol
has_special = False

for ch in password:
    if not ch.isalnum() and not ch.isspace():
        has_special = True

if has_special:
    print("Contains Special Symbol: PASS")
    score += 1
else:
    print("Contains Special Symbol: FAIL")

# Rule 5: No spaces
if " " not in password:
    print("No Spaces: PASS")
    score += 1
else:
    print("No Spaces: FAIL")

# Final password score
print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
