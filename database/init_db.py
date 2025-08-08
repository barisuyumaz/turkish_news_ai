from config.db_config import engine
from database.models import NewsEntry

def create_tables():
    NewsEntry.metadata.create_all(bind=engine)
    print("✅ Veritabanı ve tablolar oluşturuldu.")

if __name__ == "__main__":
    create_tables()


#python -m database.init_db -> to terminal