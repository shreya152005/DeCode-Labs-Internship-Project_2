# Password Strength Checker

password = input("Enter Password: ")

# Check password properties
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)

length = len(password)

# Calculate score
score = 0

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1

# Determine strength
if length < 8:
    strength = "Weak"

elif score == 2:
    strength = "Medium"

elif score >= 3:
    strength = "Strong"

else:
    strength = "Weak"

# Display result
print("\nPassword Strength:", strength)

# Suggestions for improvement
if strength != "Strong":
    print("\nSuggestions to improve your password:")

    if length < 8:
        print("- Use at least 8 characters")

    if not has_upper:
        print("- Add at least one uppercase letter (A-Z)")

    if not has_lower:
        print("- Add at least one lowercase letter (a-z)")

    if not has_digit:
        print("- Add at least one number (0-9)")

    if not has_special:
        print("- Add at least one special character (!, @, #, $, etc.)")