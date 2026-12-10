"""
pgAdmin'deki (bilgisayarınızdaki) restoran veritabanını internetteki veritabanına taşır.

Kullanım (Windows PowerShell):
    $env:DATABASE_URL="supabase-session-pooler-adresi"
    python veritabani_aktar.py

Script sizden bilgisayarınızdaki veritabanının adını ve postgres şifresini sorar,
kategorileri ve ürünleri okur, hedefte tabloları sıfırdan kurup hepsini kopyalar.
Bilgisayarınızdaki veritabanına yalnızca OKUMA yapılır, orada hiçbir şey değişmez.
"""
import getpass
import os
import sys
from pathlib import Path

import psycopg2

hedef_url = os.environ.get("DATABASE_URL")
if not hedef_url:
    sys.exit("DATABASE_URL tanımlı değil. Önce: $env:DATABASE_URL=\"...\"")

print("Bilgisayarınızdaki (pgAdmin) veritabanı:")
db_adi = input("  Veritabanı adı: ").strip()
sifre = getpass.getpass("  postgres kullanıcısının şifresi (yazarken görünmez): ")

# 1) Kaynaktan oku
kaynak = psycopg2.connect(host="localhost", port=int(os.environ.get("KAYNAK_PORT", "5432")), dbname=db_adi, user="postgres", password=sifre)
with kaynak.cursor() as imlec:
    imlec.execute("SELECT kategori_id, kategori_adi FROM Kategoriler ORDER BY kategori_id")
    kategoriler = imlec.fetchall()
    imlec.execute("SELECT urun_id, urun_adi, fiyat, kategori_id FROM Urunler ORDER BY urun_id")
    urunler = imlec.fetchall()
kaynak.close()
print(f"Okundu: {len(kategoriler)} kategori, {len(urunler)} ürün.")

# 2) Hedefte tabloları kur ve kopyala (tek transaction: hata olursa hiçbir şey yazılmaz)
sema = (Path(__file__).resolve().parent / "veritabani.sql").read_text(encoding="utf-8")
hedef = psycopg2.connect(hedef_url, sslmode="require")
with hedef, hedef.cursor() as imlec:
    imlec.execute(sema)
    imlec.executemany("INSERT INTO Kategoriler (kategori_id, kategori_adi) VALUES (%s, %s)", kategoriler)
    imlec.executemany("INSERT INTO Urunler (urun_id, urun_adi, fiyat, kategori_id) VALUES (%s, %s, %s, %s)", urunler)
    # Yeni eklenecek kayıtların numarası kaldığı yerden devam etsin
    imlec.execute("SELECT setval(pg_get_serial_sequence('kategoriler', 'kategori_id'), COALESCE(MAX(kategori_id), 1)) FROM Kategoriler")
    imlec.execute("SELECT setval(pg_get_serial_sequence('urunler', 'urun_id'), COALESCE(MAX(urun_id), 1)) FROM Urunler")
hedef.close()
print("Taşındı. Site artık bu menüyü gösterecek.")
