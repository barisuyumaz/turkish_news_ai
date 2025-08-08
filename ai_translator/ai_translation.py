# ai_model.py

import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import re

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_translation_json(news_text):
    prompt = f"""
Aşağıdaki Türkçe haberi oku ve aynı içeriği üç farklı İngilizce seviyeye göre yeniden yaz. Çıktıyı sadece aşağıdaki JSON formatında ver. Tüm alanlar (title, text, vocabulary) zorunludur.

Kurallar:
- Her seviye için mutlaka "title", "text", ve "vocabulary" alanlarını doldur.
- Her "text" alanı 100–500 İngilizce kelime içermeli. Daha kısa veya daha uzun olma.
- Her "vocabulary" alanı yalnızca 3 ila 5 İngilizce kelime içermeli. 6’dan fazla kelime olmamalı.
- Her "vocabulary" kelimesine Türkçe anlamını yaz. Örn: {{ "pollution": "kirlilik" }}
- Tüm içerikler sadece İngilizce olacak. Türkçe kelime kullanma.
- Aynı haber içeriği her seviyede farklı zorlukta anlatılmalı. Hikaye tutarlı kalmalı, sadece dil seviyesi değişmeli.
- Her "title" sadece haber başlığını içermeli, sonunda kaynak adı varsa çıkar (örneğin: "- BBC Türkçe" gibi).

Sadece aşağıdaki formatta geçerli bir JSON döndür. Başka açıklama veya yorum yazma.

{{
  "beginner": {{
    "title": "...",
    "text": "...",
    "vocabulary": {{
      "word1": "Türkçesi",
      "word2": "Türkçesi"
    }}
  }},
  "intermediate": {{
    "title": "...",
    "text": "...",
    "vocabulary": {{
      "word1": "Türkçesi",
      "word2": "Türkçesi"
    }}
  }},
  "advanced": {{
    "title": "...",
    "text": "...",
    "vocabulary": {{
      "word1": "Türkçesi",
      "word2": "Türkçesi"
    }}
  }}
}}

Türkçe haber:
\"\"\"{news_text}\"\"\"
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o", #"gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        content = response.choices[0].message.content.strip()
        if content.startswith("```"):
          content = re.sub(r"^```[a-zA-Z]*\n?", "", content)
          content = re.sub(r"```$", "", content)

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            print("❌ JSON parse hatası. İçerik:")
            print(content)
            return None
    except json.JSONDecodeError:
        print("❌ JSON parse hatası. İçerik:")
        print(content)
        return None
    except Exception as e:
        print("❌ OpenAI API hatası:", e)
        return None
