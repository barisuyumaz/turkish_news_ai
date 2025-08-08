#RETURNS LIST OF NEWS RESULTS BY FILTERING FROM INPUT KEYWORD
# news/gnews_search.py

import feedparser
from datetime import datetime, timedelta
from langdetect import detect

def turkish_lan_check(text):
    """Metnin Türkçe olup olmadığını kontrol eder."""
    try:
        return detect(text) == 'tr'
    except Exception as e:
        print(f"[LangDetect Error] {e}")
        return False

def search_gnews_and_filter(keyword):
    """
    Verilen keyword için GNews RSS araması yapar.
    Son 27 saatteki TÜRKÇE başlıklara göre sıralı haber listesi döndürür.
    """
    searched_kw = keyword.replace(" ", "+")
    rss_url = f"https://news.google.com/rss/search?q={searched_kw}&hl=tr&gl=TR&ceid=TR:tr"
    feed = feedparser.parse(rss_url)

    entries = []
    for entry in feed.entries:
        title = entry.title
        if turkish_lan_check(title):
            link = entry.link
            pub_date = datetime(*entry.published_parsed[:6])
            entries.append({
                'title': title,
                'link': link,
                'pub_date': pub_date
            })

    if not entries:
        return []

    now = datetime.now()
    recent_entries = [
        e for e in entries if now - timedelta(hours=27) <= e['pub_date'] <= now
    ]
    return sorted(recent_entries, key=lambda x: abs((now - x['pub_date']).total_seconds()))
