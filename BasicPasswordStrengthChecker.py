# Destiny Pintor
# February 3, 2026
# Password Strength Checker

# Greetings
print("Hello, user.")
print("\nLet's check your password strength!")

# Get password from user
password = input("\nPlease enter a password to check: ")

# Set up our checks
length_ok = len(password) >= 12
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_number = any(char.isdigit() for char in password)
has_special = any(char in "!@#$%^&*()_+-=[]{}|;:,.<>?" for char in password)

# Count how many requirements are met
score = sum([length_ok, has_upper, has_lower, has_number, has_special])

# Give feedback
print("\n----- Password Strength Check -----")

if score == 5:
    print("\nStrong password! \nNice job at staying secure. ")
elif score >= 3:
    print("\nMedium password - it could be better")
else:
    print("\nWeak password - needs improvement")

# Tell the user what's missing
print("\nRequirements:")
print(f"At least 12 characters" if length_ok else "At least 12 characters")
print(f"Uppercase letter" if has_upper else "Uppercase letter")
print(f"Lowercase letter" if has_lower else "Lowercase letter")
print(f"Number" if has_number else "Number")
print(f"& Special character (!@#$%...)" if has_special else "& Special character (!@#$%...)")

print("\nTIP: use a phrase")