From the menu you can add products, check prices, view history, or remove items you no longer care about.

The current version is configured for [books.toscrape.com](https://books.toscrape.com), a site built for practicing web scraping. Pointing it at a real store only requires updating a single selector line, since every site structures its HTML differently.

## Under the hood

The tool is built around a `Product` class that handles its own scraping and history, with `requests` fetching pages and `BeautifulSoup` parsing the HTML. Prices are extracted as text, cleaned, and converted to numbers before being compared and stored.

Building this involved working through some classic real-world problems: character encoding issues (the infamous Â£ bug), converting between objects and JSON, and structuring a program around classes rather than loose functions.

## Status

Functional and actively being improved. Next on the list: adapting the scraper for real retail sites and their anti-bot defenses.