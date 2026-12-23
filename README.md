# Anti Phishing: Naive Bayes + LLM

Alur: URL/email → Enter → preprocessing → Naive Bayes → LLM → blokir/izinkan

## Menjalankan
1. Pasang Ollama, lalu `ollama pull llama3.2`
2. `cd backend && pip install -r requirements.txt && python train.py && python app.py`
3. Chrome → `chrome://extensions` → Developer mode → Load unpacked → folder `extension`
4. Muat ulang tab Gmail.

API lain (kompatibel OpenAI): set LLM_BASE_URL, LLM_API_KEY, LLM_MODEL sebelum `python app.py`.

## Preprocessing
- Label: LabelEncoder (legit=0, phishing=1); split 80/20
- Email: huruf kecil, buang simbol/stopword, CountVectorizer → MultinomialNB
- URL: 8 fitur numerik, StandardScaler → GaussianNB

## Aturan keputusan
Blokir jika NB ≥ 90% atau LLM menyatakan phishing. Jika LLM mati: blokir jika NB ≥ 50%.

## Uji email (kirim ke akun sendiri)
- Phishing: subjek "Akun Anda diblokir", isi "Segera verifikasi password, klik link http://bca-klaim-hadiah.tk"
- Aman: subjek "Materi praktikum", isi "Berikut materi pembelajaran mesin minggu ini"

## Batasan
- Data bawaan hanya demo. Latih ulang dengan dataset asli: `python train.py --email email.csv --url url.csv`
- Selector Gmail bisa berubah. Chrome mungkin sudah memulai koneksi sebelum halaman ditahan.
- Isi email dikirim ke LLM; dengan Ollama tetap di komputer sendiri.
