import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

try:
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        headlines = soup.find_all("h3")

        with open("headlines.txt", "w", encoding="utf-8") as file:
            for i, headline in enumerate(headlines, start=1):
                text = headline.get_text(strip=True)
                if text:
                    file.write(f"{i}. {text}\n")
                    print(f"{i}. {text}")

        print("\nHeadlines saved to headlines.txt")
    else:
        print("Failed to fetch webpage")
        print("Status Code:", response.status_code)
except Exception as e:
    print("Error:", e)
