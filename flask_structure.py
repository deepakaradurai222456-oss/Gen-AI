from flask import Flask
from playwright.sync_api import sync_playwright

app = Flask(__name__)

def scrape_quotes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://quotes.toscrape.com")
        page.wait_for_timeout(2000)

        quotes = page.locator(".quote")
        count = quotes.count()

        data = []

        for i in range(count):
            quote = quotes.nth(i)
            text = quote.locator(".text").inner_text()
            author = quote.locator(".author").inner_text()
            data.append(f"Quote: {text}\nAuthor: {author}\n")

        with open("quotes_data1.txt", "w", encoding="utf-8") as f:
            for item in data:
                f.write(item)
                f.write("-" * 50 + "\n")

        browser.close()

@app.route("/")
def run_scraper():
    scrape_quotes()
    return "Quotes scraped and saved successfully."

if __name__ == "__main__":
    app.run(debug=True)
    
