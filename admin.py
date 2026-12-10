from flask import Blueprint, request, redirect, url_for, session
from markupsafe import escape
import psycopg2
import os

# 1. Blueprint tanımlaması (admin_app yerine admin_bp)
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')
# Şifre koda yazılmaz; Render ayarlarındaki ADMIN_SIFRE değişkeninden okunur
ADMIN_SIFRE = os.environ.get("ADMIN_SIFRE", "1234")

# Veritabanı fonksiyonun (Render ile uyumlu)
def veritabanina_baglan():
    return psycopg2.connect(os.environ.get('DATABASE_URL'), sslmode='require')

# Senin orijinal sayfa yapın
def sayfa_yapisi(icerik):
    return f"""
    <!DOCTYPE html>
    <html><head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; background: #121212; color: #fff; margin:0; min-height:100vh; display: flex; justify-content: center; align-items: center; padding: 20px; }}
        .container {{ width: 90%; max-width: 500px; background: #1a1a1a; padding: 30px; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.8); border: 1px solid #333; box-sizing: border-box; }}
        h2, h3 {{ color: #e65100; text-align: center; margin-bottom: 20px; }}
        input, select {{ width: 100%; padding: 15px; margin: 10px 0; background: #222; border: 1px solid #444; border-radius: 8px; color: white; box-sizing: border-box; font-size: 16px; }}
        button {{ width: 100%; padding: 15px; margin-top: 10px; background: #e65100; border: none; color: white; font-weight: bold; border-radius: 8px; cursor: pointer; font-size: 16px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; color: white; font-size: 14px; }}
        th {{ background: #222; padding: 10px; border-bottom: 2px solid #333; }}
        td {{ padding: 10px; border-bottom: 1px solid #333; text-align: center; }}
        a {{ color: #00bcd4; text-decoration: none; font-weight: bold; margin: 0 5px; }}
        .btn {{ display: block; width: 100%; text-align: center; background: #e65100; color: white; padding: 12px; border-radius: 8px; text-decoration: none; margin-top: 15px; box-sizing: border-box; }}
    </style></head><body>
    <div class="container">{icerik}</div>
    </body></html>"""

# 2. admin_app yerine admin_bp ile yönlendirme
@admin_bp.before_request
def guvenlik():
    if request.endpoint and 'admin' in request.endpoint and 'admin.admin_giris' not in request.endpoint:
        if not session.get('giris'): return redirect(url_for('admin.admin_giris'))

@admin_bp.route('/giris', methods=['GET', 'POST'])
def admin_giris():
    if request.method == 'POST':
        if request.form['sifre'] == ADMIN_SIFRE:
            session['giris'] = True
            return redirect(url_for('admin.admin_anasayfa'))
        return sayfa_yapisi("<h3>Hatalı Şifre!</h3><a href='/admin/giris' class='btn'>Tekrar Dene</a>")
    return sayfa_yapisi("<form method='POST'><h2>Admin Girişi</h2><input type='password' name='sifre' placeholder='Şifre' required><button type='submit'>Giriş Yap</button></form>")

@admin_bp.route('/', methods=['GET', 'POST'])
def admin_anasayfa():
    arama = request.args.get('q', '')
    baglanti = veritabanina_baglan()
    cursor = baglanti.cursor()
    query = "SELECT Urunler.urun_id, Urunler.urun_adi, Urunler.fiyat, Kategoriler.kategori_adi FROM Urunler JOIN Kategoriler ON Urunler.kategori_id = Kategoriler.kategori_id"
    params = ()
    if arama:
        # Arama metni SQL'e eklenmez, parametre olarak gönderilir (SQL Injection önlemi)
        query += " WHERE Urunler.urun_adi ILIKE %s"
        params = (f"%{arama}%",)
    cursor.execute(query + " ORDER BY Urunler.urun_id", params)
    urunler = cursor.fetchall()
    cursor.close(); baglanti.close()
    # Linkleri url_for('admin.fonksiyon') şeklinde güncelledim
    tablo = "".join([f"<tr><td>{escape(u[1])}</td><td>{u[2]} TL</td><td>{escape(u[3])}</td><td><a href='{url_for('admin.urun_duzenle', id=u[0])}'>✏️</a> | <a href='{url_for('admin.urun_sil', id=u[0])}' style='color:#ff4d4d;'>❌</a></td></tr>" for u in urunler])
    return sayfa_yapisi(f"<h2>🛠️ Yönetim Paneli</h2><form method='GET' action='{url_for('admin.admin_anasayfa')}'><input name='q' placeholder='Ürün ara...' value='{escape(arama)}'></form><a href='{url_for('admin.urun_ekle')}' class='btn'>+ Yeni Ürün Ekle</a><table><tr><th>Ürün</th><th>Fiyat</th><th>Kat.</th><th>İşlem</th></tr>{tablo}</table><a href='{url_for('admin.admin_cikis')}' class='btn' style='background:#555;'>Oturumu Kapat</a>")

@admin_bp.route('/ekle', methods=['GET', 'POST'])
def urun_ekle():
    if request.method == 'POST':
        baglanti = veritabanina_baglan()
        cursor = baglanti.cursor()
        cursor.execute("INSERT INTO Urunler (urun_adi, fiyat, kategori_id) VALUES (%s, %s, %s)", (request.form['ad'], request.form['fiyat'], request.form['kategori_id']))
        baglanti.commit(); cursor.close(); baglanti.close()
        return redirect(url_for('admin.admin_anasayfa'))
    baglanti = veritabanina_baglan()
    cursor = baglanti.cursor()
    cursor.execute("SELECT kategori_id, kategori_adi FROM Kategoriler")
    kategoriler = cursor.fetchall()
    cursor.close(); baglanti.close()
    opts = "".join([f'<option value="{k[0]}">{escape(k[1])}</option>' for k in kategoriler])
    return sayfa_yapisi(f"<form method='POST'><h3>Yeni Ürün Ekle</h3><input name='ad' placeholder='Ürün Adı' required><input name='fiyat' placeholder='Fiyat' required><select name='kategori_id'>{opts}</select><button type='submit'>Kaydet</button></form>")

@admin_bp.route('/duzenle/<int:id>', methods=['GET', 'POST'])
def urun_duzenle(id):
    baglanti = veritabanina_baglan()
    cursor = baglanti.cursor()
    if request.method == 'POST':
        cursor.execute("UPDATE Urunler SET urun_adi=%s, fiyat=%s WHERE urun_id=%s", (request.form['ad'], request.form['fiyat'], id))
        baglanti.commit(); cursor.close(); baglanti.close()
        return redirect(url_for('admin.admin_anasayfa'))
    cursor.execute("SELECT urun_adi, fiyat FROM Urunler WHERE urun_id=%s", (id,))
    u = cursor.fetchone()
    cursor.close(); baglanti.close()
    return sayfa_yapisi(f"<form method='POST'><h3>Düzenle</h3><input name='ad' value='{escape(u[0])}' required><input name='fiyat' value='{u[1]}' required><button type='submit'>Güncelle</button></form>")

@admin_bp.route('/sil/<int:id>')
def urun_sil(id):
    baglanti = veritabanina_baglan()
    cursor = baglanti.cursor()
    cursor.execute("DELETE FROM Urunler WHERE urun_id = %s", (id,))
    baglanti.commit(); cursor.close(); baglanti.close()
    return redirect(url_for('admin.admin_anasayfa'))

@admin_bp.route('/cikis')
def admin_cikis():
    session.pop('giris', None)
    return redirect(url_for('admin.admin_giris'))
