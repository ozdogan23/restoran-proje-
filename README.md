# YENİDEN - Restoran Menü ve Yönetim Sistemi

Müşteri odaklı dijital menü ve dinamik ürün yönetim sistemidir.

## Özellikler
- **Müşteri Paneli:** Kategorize edilmiş ürünler, mobil uyumlu şık arayüz.
- **Yönetim Paneli:** Admin paneli üzerinden anlık ürün ekleme, silme ve düzenleme.
- **Güvenlik:** Şifre korumalı admin girişi.

## Teknolojiler
- Python (Flask)
- PostgreSQL
- HTML/CSS (Responsive Tasarım)

## Kullanım
- QR kod üzerinden menüye erişim.
- `/admin` üzerinden yönetim paneline erişim.

## Veritabanı
- `veritabani.sql`: tablolar (Kategoriler, Urunler)
- `ornek_menu.sql`: örnek menü
- `veritabani_kur.py`: boş bir veritabanına tabloları ve örnek menüyü kurar
- `veritabani_aktar.py`: bilgisayardaki (pgAdmin) menüyü internetteki veritabanına taşır

## Yayına alma (Render + Supabase)
1. Supabase'de proje aç, **Connect → Session pooler** adresini kopyala.
2. Menüyü taşı (PowerShell):
   ```
   $env:DATABASE_URL="supabase-session-pooler-adresi"
   python veritabani_aktar.py
   ```
3. Render → **New + → Blueprint** → bu repo. `DATABASE_URL` (Supabase adresi) ve `ADMIN_SIFRE` değerlerini gir → **Apply**.
