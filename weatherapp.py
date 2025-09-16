# Simple Weather App 🌦️

import requests

def get_weather(city):
    api_key = "2b8c677c5ac9cdc0050435c1b011909d"  
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(base_url)
    data = response.json()

    if data["cod"] != 200:
        print("⚠️ City not found! Please try again.")
    else:
        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        print(f"🌆 Weather in {city}: {weather}")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"💧 Humidity: {humidity}%")

print("🌦️ Welcome to the Weather App!")
while True:
    city = input("Enter city name (or type 'exit' to quit): ")
    if city.lower() == "exit":
        print("👋 Exiting Weather App... Bye!")
        break
    get_weather(city)
