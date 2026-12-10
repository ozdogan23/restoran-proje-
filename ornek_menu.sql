-- Örnek menü (yalnızca veritabani_kur.py kullanır)

-- Kategori adları restoran.py içindeki kapak resimleriyle (RESIM_MAP) aynıdır
INSERT INTO Kategoriler (kategori_adi) VALUES
    ('Ana Yemekler'), ('Tatlılar'), ('Dondurmalar'),
    ('Kahveler'), ('Sıcak İçecekler'), ('Soğuk İçecekler');

-- Örnek ürünler: gerçek menüyü /admin panelinden düzenleyebilirsiniz
INSERT INTO Urunler (urun_adi, fiyat, kategori_id)
SELECT u.ad, u.fiyat, k.kategori_id
FROM (VALUES
    ('Izgara Köfte',          320, 'Ana Yemekler'),
    ('Tavuk Şiş',             280, 'Ana Yemekler'),
    ('Kuzu Tandır',           450, 'Ana Yemekler'),
    ('Fıstıklı Baklava',      180, 'Tatlılar'),
    ('Künefe',                160, 'Tatlılar'),
    ('Sütlaç',                 95, 'Tatlılar'),
    ('Fıstıklı Dondurma',     110, 'Dondurmalar'),
    ('Çikolatalı Dondurma',   100, 'Dondurmalar'),
    ('Türk Kahvesi',           70, 'Kahveler'),
    ('Latte',                  95, 'Kahveler'),
    ('Filtre Kahve',           85, 'Kahveler'),
    ('Çay',                    25, 'Sıcak İçecekler'),
    ('Sahlep',                 80, 'Sıcak İçecekler'),
    ('Ayran',                  35, 'Soğuk İçecekler'),
    ('Limonata',               75, 'Soğuk İçecekler'),
    ('Maden Suyu',             30, 'Soğuk İçecekler')
) AS u(ad, fiyat, kategori)
JOIN Kategoriler k ON k.kategori_adi = u.kategori;
