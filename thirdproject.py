import random
import string

def generate_password(length):
    # Check minimum password length
    if length < 4:
        return "Password length must be at least 4 characters."

    # Character groups
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = string.punctuation

    # Ensure password contains at least one character from each group
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(numbers),
        random.choice(symbols)
    ]

    # Combine all available characters
    all_characters = lowercase + uppercase + numbers + symbols

    # Fill remaining password length
    for i in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle password characters
    random.shuffle(password)

    # Convert list to string
    return ''.join(password)


# Main Program
print("=" * 40)
print("      RANDOM PASSWORD GENERATOR")
print("=" * 40)

try:
    length = int(input("Enter password length: "))

    generated_password = generate_password(length)

    print("\nGenerated Password:", generated_password)

except ValueError:
    print("\nError: Please enter a valid number.")