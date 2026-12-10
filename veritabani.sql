-- =====================================================================
--  YENİDEN Restoran — veritabanı şeması (tablolar)
--  veritabani_kur.py ve veritabani_aktar.py bu dosyayı çalıştırır.
--  Dikkat: Tablolar varsa siler ve yeniden kurar.
-- =====================================================================

DROP TABLE IF EXISTS Urunler;
DROP TABLE IF EXISTS Kategoriler;

CREATE TABLE Kategoriler (
    kategori_id  SERIAL PRIMARY KEY,
    kategori_adi VARCHAR(60) NOT NULL UNIQUE
);

CREATE TABLE Urunler (
    urun_id     SERIAL PRIMARY KEY,
    urun_adi    VARCHAR(120) NOT NULL,
    fiyat       NUMERIC(10,2) NOT NULL CHECK (fiyat >= 0),
    kategori_id INT NOT NULL REFERENCES Kategoriler(kategori_id)
);

CREATE INDEX idx_urunler_kategori ON Urunler(kategori_id);
