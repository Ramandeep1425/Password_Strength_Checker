import re
print("=" * 50)
print("      PASSWORD STRENGTH CHECKER")
print("=" * 50)

print("\nPassword Requirements:")
print("✔ Minimum 8 characters")
print("✔ At least one uppercase letter")
print("✔ At least one lowercase letter")
print("✔ At least one number")
print("✔ At least one special character")

print("-" * 50)

password = input("Enter your password: ")
score = 0
suggestions = []
if len(password) >= 8:
    score += 1
else:
    suggestions.append("Password should be at least 8 characters long.")

if re.search(r"[A-Z]", password):
    score += 1
else:
    suggestions.append("Add at least one uppercase letter.")

if re.search(r"[a-z]", password):
    score += 1
else:
    suggestions.append("Add at least one lowercase letter.")

if re.search(r"\d", password):
    score += 1
else:
    suggestions.append("Add at least one number.")

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
else:
    suggestions.append("Add at least one special character.")
if score == 5:
    print("Very Strong Password")

elif score == 4:
    print("Strong Password")

elif score == 3:
    print("Medium Password")

elif score == 2:
    print("Weak Password")

else:
    print("Very Weak Password")     

print("\nPassword Score:", score, "/5")

percentage = (score / 5) * 100
print(f"Password Strength: {percentage:.0f}%")

print("\nSuggestions:")

if len(suggestions) == 0:
    print("Excellent! Your password is strong.")
else:
    for suggestion in suggestions:
        print("-", suggestion)