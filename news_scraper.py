import requests
from bs4 import BeautifulSoup

def scrape_news_headlines(url):
    """
    Scrapes news headlines from a URL and saves them to 'headlines.txt'.
    """
    try:
        # Fetch the HTML content from the URL.
        response = requests.get(url)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx).

        # Parse the HTML content using BeautifulSoup.
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find all h2 and h3 tags which commonly contain headlines.
        headlines = soup.find_all(['h2', 'h3'])

        # Open a new file to write the headlines.
        with open('headlines.txt', 'w', encoding='utf-8') as f:
            for headline in headlines:
                # Extract the text and remove leading/trailing whitespace.
                title = headline.get_text(strip=True)
                if title:
                    f.write(title + '\n')
        
        print("Headlines saved to 'headlines.txt'")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # URL of the news website to scrape.
    news_url = "https://www.bbc.com/news"
    scrape_news_headlines(news_url)



