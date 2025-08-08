from sqlalchemy.orm import sessionmaker
from database.models import NewsEntry
from config.db_config import engine

Session = sessionmaker(bind=engine)

def store_news_entry(keyword, category, title, link, date, translated):
    session = Session()
    try:
        entry = NewsEntry(
            keyword=keyword,
            category=category,
            original_title=title,
            original_link=link,
            original_date=date,
            translated_json=translated
        )
        session.add(entry)
        session.commit()
        print(f"✅ {title} eklendi.")
    except Exception as e:
        session.rollback()
        print(f"❌ DB ekleme hatası: {e}")
    finally:
        session.close()
