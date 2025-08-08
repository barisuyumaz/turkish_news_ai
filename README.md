# Turkish News Processing Pipeline

## Overview
This project automates the process of collecting and processing Turkish news based on trending topics.  
It fetches real-time trending keywords from Google Trends, finds related articles on Google News, and uses GPT to rewrite the content in **three English proficiency levels**: beginner, intermediate, and advanced.  
All processed data is stored in a PostgreSQL database for further use in applications, research, or websites.

## Features
- **Automatic keyword extraction** from Google Trends.
- **News gathering** from Google News based on trending keywords.
- **Multi-level English rewrites** (Beginner, Intermediate, Advanced) using GPT.
- **Structured vocabulary lists** (3–5 words per article with Turkish meanings).
- **PostgreSQL storage** for structured and reusable data.
- **Error handling** for consistent JSON output from GPT.

## Workflow
1. Get trending keywords from Google Trends.
2. Search Google News for relevant articles.
3. Send the original Turkish article to GPT for multi-level English rewriting.
4. Save the results in PostgreSQL, including:
   - Original news data (title, link, date)
   - Three English versions
   - Vocabulary lists
5. Use the stored data in your applications, websites, or analysis tools.

## Tech Stack
- **Python**
- **Selenium / BeautifulSoup** – Web scraping
- **OpenAI GPT API** – Content rewriting and vocabulary generation
- **PostgreSQL + SQLAlchemy** – Data storage and management
- **dotenv** – Environment variable management

## Example Output (JSON)
```json
{
  "beginner": {
    "title": "Earthquake Hits Istanbul",
    "text": "An earthquake happened in Istanbul today. Many people felt the shaking...",
    "vocabulary": {
      "earthquake": "deprem",
      "shake": "sallamak",
      "rescue": "kurtarmak"
    }
  },
  "intermediate": {
    "title": "Earthquake Strikes Istanbul",
    "text": "A moderate earthquake struck Istanbul today, causing panic among residents...",
    "vocabulary": {
      "moderate": "orta şiddetli",
      "panic": "panik",
      "evacuate": "tahliye etmek"
    }
  },
  "advanced": {
    "title": "Istanbul Rocked by Earthquake",
    "text": "A seismic event of moderate intensity occurred in Istanbul today, prompting...",
    "vocabulary": {
      "seismic": "sismik",
      "intensity": "şiddet",
      "prompt": "neden olmak"
    }
  }
}
```
<img width="985" height="469" alt="image" src="https://github.com/user-attachments/assets/62c64fa0-f115-4b63-8b0a-2c3769b289c7" />
-
<img width="1872" height="204" alt="image" src="https://github.com/user-attachments/assets/50e163db-51a4-4972-8a0e-a96f0414e21a" />

## Installation
1. Clone the repository:
```bash
git clone https://github.com/barisuyumaz/turkish_news_ai.git
cd turkish_news_ai
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Create a `.env` file and add your API keys:
```
OPENAI_API_KEY=your_openai_api_key
DB_HOST=...
DB_PORT=..
DB_NAME=..
DB_USER=..
DB_PASSWORD=..
```
4. Run the script:
```bash
python main.py
```

## License
MIT License
