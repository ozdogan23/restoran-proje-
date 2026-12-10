"""
Boş bir veritabanına tabloları ve ÖRNEK menüyü kurar.
Kendi menünüzü pgAdmin'den taşımak için veritabani_aktar.py kullanın.

Kullanım (Windows PowerShell):
    $env:DATABASE_URL="supabase-session-pooler-adresi"
    python veritabani_kur.py

Dikkat: Tablolar varsa silinip yeniden kurulur (menüdeki değişiklikler gider).
"""
import os
import sys
from pathlib import Path

import psycopg2

url = os.environ.get("DATABASE_URL")
if not url:
    sys.exit("DATABASE_URL tanımlı değil. Önce: $env:DATABASE_URL=\"...\"")

klasor = Path(__file__).resolve().parent
sql = (klasor / "veritabani.sql").read_text(encoding="utf-8") + (klasor / "ornek_menu.sql").read_text(encoding="utf-8")
baglanti = psycopg2.connect(url, sslmode="require")
with baglanti, baglanti.cursor() as imlec:
    imlec.execute(sql)
    imlec.execute("SELECT COUNT(*) FROM Kategoriler")
    kategori = imlec.fetchone()[0]
    imlec.execute("SELECT COUNT(*) FROM Urunler")
    urun = imlec.fetchone()[0]
baglanti.close()
print(f"Hazır: {kategori} kategori, {urun} ürün.")
