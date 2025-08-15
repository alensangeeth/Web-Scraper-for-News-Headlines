import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"  # You can change this to any public news site
OUTPUT_FILE = "headlines.txt"

def fetch_html(url):
    response = requests.get(url)
    response.raise_for_status()  # Stop if request fails
    return response.text

def parse_headlines(html):
    soup = BeautifulSoup(html, "html.parser")
    # For BBC, headlines are in <h2> with class "sc-..."; adapt for other sites
    headlines = [h.get_text(strip=True) for h in soup.find_all("h2")]
    return headlines

def save_headlines(headlines, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for headline in headlines:
            file.write(headline + "\n")

def main():
    print("Fetching headlines...")
    html = fetch_html(URL)
    headlines = parse_headlines(html)
    
    if headlines:
        save_headlines(headlines, OUTPUT_FILE)
        print(f"Saved {len(headlines)} headlines to {OUTPUT_FILE}")
    else:
        print("No headlines found.")

if __name__ == "__main__":
    main()
