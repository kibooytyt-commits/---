import time
import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

response = requests.get(URL, headers=HEADERS, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.select(".quote")

for item in quotes[:3]:
    text = item.select_one(".text").get_text(strip=True)
    author = item.select_one(".author").get_text(strip=True)
    print(f"{author}: {text}")
    time.sleep(0.5)