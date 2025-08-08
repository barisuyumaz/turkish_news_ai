import pandas as pd

def local_filter_and_order(df):
    #LOCAL FILTER
    #Filtering steps.
    #1. Eliminate duplicate rows in "Trends" column.
    #2. Eliminate rows with < 2 characters in "Trends" column.
    #3. Remove "+" character from "Search Volume" rows, replace "K" with "000". Then converty all types to int. Finally order keywords by their Search Volume. 
    #4. Order categories by one by one according to Search Volume high to low.
    """
    Verilen DataFrame'de:
    1. 'Trend' sütununda tekrar edenleri siler,
    2. 2 karakterden kısa olanları çıkarır,
    3. 'Search Volume' sütununu temizler ve int'e çevirir,
    4. 'Search Volume'a göre azalan sıralar,
    5. Her kategoriden sırayla birer tane olacak şekilde tüm verileri sıralar.
    """
    
    # 1. "Trend" sütununda tekrar eden satırları sil
    df = df.drop_duplicates(subset=["Trend"])

    # 2. "Trend" sütununda 2 karakterden kısa olanları sil
    df = df[df["Trend"].str.len() >= 2]

    # 3. "Search Volume" sütununu temizle ve int'e çevir
    def clean_search_volume(val):
        if pd.isnull(val):
            return 0
        val = str(val).replace("+", "").replace("K", "000")
        try:
            return int(val)
        except ValueError:
            return 0

    df["Search Volume"] = df["Search Volume"].apply(clean_search_volume)

    # Search Volume'a göre azalan sırala
    df = df.sort_values(by="Search Volume", ascending=False)

    # Her kategoriden sırayla birer tane olacak şekilde tüm verileri sırala
    ordered = []
    dfs = {cat: cat_df.reset_index(drop=True) for cat, cat_df in df.groupby("Category")}
    max_len = max(len(cat_df) for cat_df in dfs.values())

    for i in range(max_len):
        for cat in dfs:
            if i < len(dfs[cat]):
                ordered.append(dfs[cat].iloc[i])

    final_df = pd.DataFrame(ordered)
    return final_df

# Kullanım örneği:
# df = pd.read_excel("trending_keywords_2025-07-31_21-06-29.xlsx")
# filtered_df = local_filter_and_order(df)