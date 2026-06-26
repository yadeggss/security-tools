import re

def check_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Too short - use at least 8 characters")

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("⚠️  Stronger if 12+ characters")

    # Uppercase
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("❌ Add uppercase letters (A-Z)")

    # Lowercase
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Add lowercase letters (a-z)")

    # Numbers
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("❌ Add numbers (0-9)")

    # Special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        feedback.append("❌ Add special characters (!@#$% etc)")

    # Common passwords
    common = ["password", "123456", "qwerty", "abc123", "letmein", "admin"]
    if password.lower() in common:
        score = 0
        feedback.append("🚨 This is a extremely common password!")

    # Rating
    print(f"\nPassword: {'*' * len(password)}")
    print(f"Score: {score}/6")

    if score <= 2:
        print("Strength: 🔴 WEAK")
    elif score <= 4:
        print("Strength: 🟡 MODERATE")
    else:
        print("Strength: 🟢 STRONG")

    if feedback:
        print("\nFeedback:")
        for tip in feedback:
            print(f"  {tip}")
    else:
        print("\n✅ Great password!")

# --- Run it ---
while True:
    password = input("\nEnter a password to check (or 'quit' to exit): ")
    if password.lower() == 'quit':
        break
    check_password(password)