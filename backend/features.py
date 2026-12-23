import re
from urllib.parse import urlsplit

STOP = set("yang dan di ke dari untuk dengan ini itu the a an to of and is in for".split())
WORDS = ("login", "verify", "verifikasi", "secure", "account", "update", "klaim", "claim", "hadiah", "bonus", "otp", "password")

def clean(text):
    """Preprocessing teks: huruf kecil, ganti link/angka, buang simbol dan stopword."""
    t = re.sub(r"https?://\S+|www\.\S+", " tautan ", str(text).lower())
    t = re.sub(r"\d+", " angka ", t)
    return " ".join(w for w in re.findall(r"[a-z]+", t) if w not in STOP)

def url_features(url):
    u = url if "://" in url else "http://" + url
    host = urlsplit(u).hostname or ""
    return [len(u), host.count("."), host.count("-"), sum(c.isdigit() for c in host),
            int("@" in u), int(u.startswith("https")), int(bool(re.fullmatch(r"[\d.]+", host))),
            sum(w in u.lower() for w in WORDS)]
