def check_password_strength(password):
    strength = 0
    suggestions = []

    # Check length
    if len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Check lowercase
    if any(char.islower() for char in password):
        strength += 1
    else:
        suggestions.append("Add lowercase letters")

    # Check uppercase
    if any(char.isupper() for char in password):
        strength += 1
    else:
        suggestions.append(" Add uppercase letters")

    # Check digits
    if any(char.isdigit() for char in password):
        strength += 1
    else:
        suggestions.append(" Add numbers")

    # Check special characters
    special_chars = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"
    if any(char in special_chars for char in password):
        strength += 1
    else:
        suggestions.append(" Add special characters")

    # Determine password strength
    if strength == 5:
        strength_text = "Very Strong"
    elif strength == 4:
        strength_text = "Strong"
    elif strength == 3:
        strength_text = "Moderate"
    else:
        strength_text = "Weak"

    return strength_text, suggestions

# User input
password = input("Enter your password: ")
strength, suggestions = check_password_strength(password)

print(f"Password Strength: {strength}")
if suggestions:
    print("Suggestions to improve:\n ", "\n ".join(suggestions))
