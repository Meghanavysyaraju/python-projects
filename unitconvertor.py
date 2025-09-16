# Unit Converter 🔄

def length_converter():
    print("\n--- Length Converter ---")
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"{km} km = {miles} miles")

def weight_converter():
    print("\n--- Weight Converter ---")
    kg = float(input("Enter weight in kilograms: "))
    pounds = kg * 2.20462
    print(f"{kg} kg = {pounds} lbs")

def temperature_converter():
    print("\n--- Temperature Converter ---")
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit}°F")

while True:
    print("\n--- Unit Converter Menu ---")
    print("1. Length (km → miles)")
    print("2. Weight (kg → lbs)")
    print("3. Temperature (°C → °F)")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        length_converter()
    elif choice == "2":
        weight_converter()
    elif choice == "3":
        temperature_converter()
    elif choice == "4":
        print("👋 Exiting Unit Converter... Bye!")
        break
    else:
        print("⚠️ Invalid choice! Please try again.")
