from playwright.sync_api import sync_playwright

def scrape_quotes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Open website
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

        # Save to file
        with open("quotes_data.txt", "w", encoding="utf-8") as f:
            for item in data:
                f.write(item)
                f.write("-" * 50 + "\n")

        print("Quotes scraped and saved successfully.")

        browser.close()

if __name__ == "__main__":
    scrape_quotes()
