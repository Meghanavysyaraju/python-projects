# Web Scraping Tool 🕸️

import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    try:
        response = requests.get(url)
        if response.status_code != 200:
            print("⚠️ Failed to fetch the website!")
            return

        soup = BeautifulSoup(response.text, "html.parser")
        
        # Example: Extract all headings (h1, h2, h3)
        print("\n--- Headings Found ---")
        for tag in ["h1", "h2", "h3"]:
            headings = soup.find_all(tag)
            for h in headings:
                print(f"{tag}: {h.get_text(strip=True)}")

    except requests.exceptions.RequestException as e:
        print("⚠️ Error:", e)

print("🌐 Welcome to Web Scraping Tool!")
while True:
    url = input("\nEnter website URL (or type 'exit' to quit): ")
    if url.lower() == "exit":
        print("👋 Exiting Web Scraping Tool... Bye!")
        break
    scrape_website(url)
