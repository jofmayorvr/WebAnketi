from flask import Flask
from flask import render_template
from flask import request
from pymongo import MongoClient


app = Flask(__name__)

uri="mongodb+srv://miracbuyukoglu_db_user:ljwAltCE7HA6xNz2@webanketdata.y4dk7on.mongodb.net/?appName=WebAnketData"

client = MongoClient(uri)

db = client["AnketSistemi"]
collection = db["katilimcilar"]

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/kaydet', methods=['POST'])
def kaydet():
    # Formdan verileri çekiyoruz
    ad_soyad = request.form.get('ad_soyad')
    egitim = request.form.get('egitim')
    deneyim = request.form.get('deneyim')
    yas = request.form.get('yas')
    teknolojiler = request.form.getlist('tech')
    mesaj = request.form.get('mesaj')

    # MongoDB'ye kaydedilecek sözlük yapısı
    anket_verisi = {
        "ad_soyad": ad_soyad,
        "egitim": egitim,
        "deneyim": deneyim,
        "yas": yas,
        "teknolojiler": teknolojiler,
        "mesaj": mesaj
    }

    # Veriyi MongoDB'ye gönder
    collection.insert_one(anket_verisi)

    print(f"Başarıyla kaydedildi: {ad_soyad}")
    return render_template('kaydedildi.html')

    return render_template("kaydedildi.html")

# Bu kısım sunucuyu başlatır
if __name__ == '__main__':
    app.run(debug=True)