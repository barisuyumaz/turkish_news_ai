from gtrends.googletrends_scraper import GoogleTrendsScraper
from gtrends.gtrends_results_filter import local_filter_and_order
from gnews.gnews_search import search_gnews_and_filter
from gnews.content_fetcher import LinkCheckNGetContent
from ai_translator.ai_translation import generate_translation_json
from database.operations import store_news_entry
import datetime
import pandas as pd

def main():
    """
    #Get Google Trends
    scraper = GoogleTrendsScraper(headless=True)
    try:
        #Only take the keywords that are in the last 24 hours.
        selected_categories = [16, 15, 4, 13, 2, 8, 20, 6, 17, 18, 5]
        scraper.scrape_all_categories(selected_categories)
        
        gtrends_daily_table_df = scraper.return_df()
        trends = local_filter_and_order(gtrends_daily_table_df) #Order and filter google trends table
        trends.to_excel('trends.xlsx', index=False)
    finally:
        scraper.close()
    #---
    """
    trends = pd.read_excel("trends.xlsx")

    news_count_in_execute = 0

    checker = LinkCheckNGetContent(headless=True)
    try:
        for _, row in trends.iterrows():
            if news_count_in_execute < 5:
                keyword = row['Trend']
                category = row['Category']
                print("Gtrends Sıradaki Kw/Cat:", keyword, category)

                gnews_results = search_gnews_and_filter(keyword)

                news_didnt_add = True 
                for news in gnews_results:
                    if news_didnt_add:
                        original_url = checker.get_current_url(news['link'])

                        content = checker.fetch_and_extract_content(original_url)
                        if content and 500 < len(content) < 10000:
                            result_json = generate_translation_json(content)
                            if result_json:
                                store_news_entry(
                                    keyword=keyword,
                                    category=category,
                                    title=news['title'],
                                    link=original_url,
                                    date=news['pub_date'],
                                    translated=result_json
                                )
                                news_count_in_execute += 1
                                news_didnt_add = False

    finally:
        checker.close()

if __name__ == "__main__":
    main()
