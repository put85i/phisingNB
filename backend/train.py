"""Latih 2 model: email (MultinomialNB) dan URL (GaussianNB).
python train.py [--email email.csv] [--url url.csv]   kolom: text,label / url,label (phishing|legit)"""
import argparse, joblib, pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB, GaussianNB
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
from features import clean, url_features

# DATA DEMO (buatan, hanya agar program jalan). Ganti dengan dataset asli untuk laporan.
BAD = ["akun anda diblokir segera verifikasi password klik link", "selamat anda menang hadiah klaim sekarang kirim data rekening",
 "urgent your account is suspended verify your password now", "kode otp anda diperlukan balas segera atau akun ditutup",
 "tagihan tertunggak bayar hari ini klik tautan berikut", "you won a prize claim now click this link",
 "pembaruan keamanan bank masukkan pin dan nomor kartu", "unusual login detected confirm your identity immediately",
 "paket anda tertahan unduh aplikasi apk untuk cek resi", "refund tersedia isi data kartu kredit sebelum hangus"]
OK = ["jadwal rapat tim besok pukul sepuluh di ruang dosen", "berikut materi praktikum pembelajaran mesin minggu ini",
 "terima kasih sudah mengumpulkan tugas nilai akan diumumkan", "meeting notes attached see you next week",
 "laporan bulanan proyek sudah saya lampirkan mohon ditinjau", "undangan seminar informatika di kampus hari jumat",
 "your order has shipped thank you for shopping", "halo apakah kamu jadi ikut makan siang nanti",
 "pengumuman libur semester dan jadwal perkuliahan", "can you review the draft document when you have time"]
BAD_URL = ["http://192.168.10.5/bank/login", "http://secure-login-verify.account-update.xyz/signin", "http://paypa1.com.verify-user.top/login",
 "http://bca-klaim-hadiah.tk/verifikasi", "http://user@evil-site.ru/update/password", "http://free-gift.claim-now.click/?id=99281",
 "http://dana-bonus.web-login.ml/otp", "http://appleid.confirm-account.gq/secure"]
OK_URL = ["https://www.google.com/", "https://github.com/scikit-learn", "https://www.kaggle.com/datasets", "https://id.wikipedia.org/wiki/Teorema_Bayes",
 "https://www.youtube.com/watch", "https://mail.google.com/mail/u/0", "https://www.tokopedia.com/", "https://stackoverflow.com/questions"]

def load(path, col, bad, ok):
    if path:
        return pd.read_csv(path)[[col, "label"]].dropna()
    print(f"PERINGATAN: memakai data demo untuk '{col}', akurasinya tidak bermakna.")
    return pd.DataFrame({col: bad + ok, "label": ["phishing"] * len(bad) + ["legit"] * len(ok)})

def train(X, labels, model, name):
    enc = LabelEncoder()
    y = enc.fit_transform(labels.str.lower().str.strip())
    assert list(enc.classes_) == ["legit", "phishing"], "label harus 'legit' / 'phishing'"
    a, b, c, d = train_test_split(X, y, test_size=0.2, random_state=0, stratify=y)
    model.fit(a, c)          # vectorizer/scaler hanya di-fit pada data latih
    pred = model.predict(b)
    print(f"\n== {name} ==\n{confusion_matrix(d, pred)}\nAkurasi: {accuracy_score(d, pred):.2f}")
    print(classification_report(d, pred, target_names=enc.classes_, zero_division=0))
    joblib.dump(model, f"{name}.joblib")

p = argparse.ArgumentParser(); p.add_argument("--email"); p.add_argument("--url"); a = p.parse_args()
e = load(a.email, "text", BAD, OK)
train(e.text.map(clean), e.label, make_pipeline(CountVectorizer(ngram_range=(1, 2)), MultinomialNB(alpha=1.0)), "email")
u = load(a.url, "url", BAD_URL, OK_URL)
train([url_features(x) for x in u.url], u.label, make_pipeline(StandardScaler(), GaussianNB()), "url")
