
# Gamerant News Scraper

A simple Python Selenium script to collect news article titles and links from [Gamerant Gaming](https://gamerant.com/gaming/) and save them to a text file.

---

## Features
- Automatically opens the Gamerant Gaming page.
- Waits for the news titles to load dynamically.
- Extracts all article titles and their URLs.
- Saves the results in `titles.txt` in a clean format.

---

## Requirements
- Python 3.8 or higher
- Google Chrome browser installed
- Python packages:
```bash
pip install selenium webdriver-manager
````

* Optional: For headless mode, Chrome runs without opening a browser window.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/gamerant-news-scraper.git
cd gamerant-news-scraper
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

> Or manually install `selenium` and `webdriver-manager`.

---

## Usage

1. Run the script:

```bash
python main.py
```

2. The script will open the Gamerant Gaming page, wait for the news to load, and extract all titles.
3. The output will be saved to `titles.txt` in the same folder, including:

   * Article title
   * Article URL

---

## Notes

* `options.headless = True` runs Chrome in the background. Set it to `False` to see the browser window for debugging.
* Make sure your Chrome browser is up to date for `webdriver-manager` to work properly.
* This script is intended for **personal use and learning purposes**.

---

## Folder Structure

```
gamerant-news-scraper/
├─ main.py          # Selenium scraper script
├─ titles.txt       # Output file (generated)
├─ requirements.txt # Python dependencies
```

---

## License

MIT License — free to use and modify.

```
