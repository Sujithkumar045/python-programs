import random
import string


def generate_password(length: int) -> str:
    # Define the character pool: letters, digits, and punctuation
    characters = string.ascii_letters + string.digits + string.punctuation

    # Use random.choice to pick characters securely
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


# Main program
if __name__ == "__main__":
    try:
        # Ask user for desired password length
        length = int(input("Enter desired password length: "))

        if length < 4:
            print("Password length should be at least 4 for security.")
        else:
            print("Generated Password:", generate_password(length))
    except ValueError:
        print("Please enter a valid number.")
