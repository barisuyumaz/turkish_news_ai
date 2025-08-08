from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import trafilatura

class LinkCheckNGetContent:
    def __init__(self, headless=True):
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        self.service = Service()
        self.driver = webdriver.Chrome(service=self.service, options=chrome_options)

    def get_current_url(self, link, wait_time=2):
        try:
            self.driver.get(link)
            time.sleep(wait_time)
            return self.driver.current_url
        except Exception as e:
            print("Hata:", e)
            return None

    
    def fetch_and_extract_content(self, url_par):
        """
        Verilen URL'den HTML içeriğini çeker ve metin içeriğini çıkarır.
        """
        try:
            html = trafilatura.fetch_url(url_par)
            if html:
                content = trafilatura.extract(html, include_comments=False, include_tables=True)
                return content
            else:
                print(f"URL'den içerik alınamadı: {url_par}")
                return None
        except Exception as e:
            print(f"İçerik çekme hatası: {e}")
            return None
    
    def close(self):
        self.driver.quit()

# Kullanım örneği:
# checker = LinkChecker(headless=True)
# url = checker.get_current_url("https://news.google.com/rss/search?q=hava+durumu&hl=tr&gl=TR&ceid=TR:tr")
# print(url)
# checker.close()