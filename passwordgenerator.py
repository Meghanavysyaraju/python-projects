# Password Generator 🔑

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

print("🔒 Welcome to the Password Generator!")

while True:
    try:
        length = int(input("Enter password length: "))
        if length < 4:
            print("⚠️ Password length should be at least 4.")
            continue
        password = generate_password(length)
        print(f"✅ Generated Password: {password}")
    except ValueError:
        print("⚠️ Please enter a valid number!")

    choice = input("Do you want to generate another password? (yes/no): ").lower()
    if choice != "yes":
        print("👋 Exiting Password Generator... Bye!")
        break
