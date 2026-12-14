**Insomnia Scraper**

A Python automation tool that monitors [Insomnia.gr](https://www.insomnia.gr/classifieds/) classifieds in real time for underpriced, high-liquidity electronics in Athens and sends instant Telegram alerts for fast-flip opportunities.

### Architecture

- `scraper.py`
  - Queries Insomnia classifieds using `requests.Session()` with browser headers and randomized backoff retries
  - Parses listings with `BeautifulSoup` and skips already-seen ads via SQLite lookup
  - Applies local pre-filters (price range, Greek text normalization, banned/required keywords) to eliminate junk before spending API tokens
  - Passes qualified listings to `evaluate_listing()`, verifies profit thresholds, triggers Telegram alerts, and persists results
  - save listing to `sqlite3` database
- `appraiser.py`
  - Defines the `DealVerdict` Pydantic schema for structured JSON responses
  - Connects to the Gemini API (`evaluate_listing()`) with automatic model fallback and retry handling to estimate listing listing 48-hour Athens resale value, liquidity tier and battery/defect deductions
- `database.py`
  - Manages the local `sqlite3` database to save listings and prevent duplicate alerts
- `notifier.py`
  - Formats deal breakdowns and alerts user via the Telegram Bot API


### Setup
1. Download libraries/dependencies: 
   ```bash
   pip install -r requirements.txt
2. Create `.env` file in your working directory:
```
GEMINI_API_KEY = YOUR_API_KEY
CHAT_ID = YOUR_CHAT_ID
BOT_TOKEN = YOUR_BOT_TOKEN
FILE_PATH = YOUR_FILE_PATH
```
3. Run the scraper:
  
`python scraper.py`

(Optionally, you can set up the script to run on logon via Task Scheduler)