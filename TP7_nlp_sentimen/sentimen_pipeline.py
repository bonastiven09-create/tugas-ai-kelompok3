"""
TP7 - Analisis sentimen opini publik (Bahasa Indonesia) dengan TF-IDF + Logistic Regression.
Tugas bersifat NETRAL: skrip ini mengukur opini yang ada di data, bukan mendukung calon mana pun.

Format CSV input (kolom wajib):
    id, kandidat, komentar, label
    label = positif / negatif / netral (dilabeli manual oleh kelompok, lihat panduan_labeling.md)
    Jangan sertakan nama pengguna atau data pribadi. Kolom 'id' harus acak (bukan username).

Pemakaian:
    python3 sentimen_pipeline.py data_komentar_anonim.csv
"""
import re, sys
import numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report, confusion_matrix
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# Kata negasi TIDAK BOLEH dibuang (mengubah makna sentimen)
NEGASI = {"tidak", "tak", "bukan", "belum", "jangan", "tanpa", "gak", "ga", "nggak", "enggak"}

stemmer = StemmerFactory().create_stemmer()
stop_all = set(StopWordRemoverFactory().get_stop_words())
STOP = stop_all - NEGASI

def preprocess(teks: str) -> str:
    t = str(teks).lower()                                   # 1. case folding
    t = re.sub(r"https?://\S+|www\.\S+", " ", t)            # 2. cleaning: link
    t = re.sub(r"[@#]\w+", " ", t)                          #    mention & hashtag
    t = re.sub(r"[^a-z\s]", " ", t)                         #    angka, simbol, tanda baca
    t = re.sub(r"(.)\1{2,}", r"\1\1", t)                    #    huruf berulang: "enaaaak" -> "enaak"
    tokens = t.split()                                      # 3. tokenizing
    tokens = [w for w in tokens if w not in STOP]           # 4. stopword removal (negasi dipertahankan)
    tokens = [stemmer.stem(w) for w in tokens]              # 5. stemming (Sastrawi)
    return " ".join(tokens)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data_komentar_anonim.csv"
    df = pd.read_csv(path).dropna(subset=["komentar", "label"])
    df["bersih"] = df["komentar"].map(preprocess)
    print("Distribusi label:\n", df["label"].value_counts().to_string(), "\n")

    teks = df["bersih"].astype(str).to_numpy()
    y = df["label"].astype(str).to_numpy()
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    pipe = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
                         LogisticRegression(max_iter=1000, class_weight="balanced"))
    pred = cross_val_predict(pipe, teks, y, cv=cv)
    print("== Evaluasi 5-fold cross-validation ==")
    print(classification_report(y, pred, zero_division=0))
    print("Confusion matrix (baris=label asli, kolom=prediksi):")
    labels = sorted(set(y))
    print(pd.DataFrame(confusion_matrix(y, pred, labels=labels), index=labels, columns=labels), "\n")

    # Kata penentu per label (dari model yang dilatih pada seluruh data)
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    X = vec.fit_transform(teks)
    clf = LogisticRegression(max_iter=1000, class_weight="balanced").fit(X, y)
    fitur = np.array(vec.get_feature_names_out())
    print("== Kata penentu tiap label (top 10) ==")
    for i, lab in enumerate(clf.classes_):
        if len(clf.classes_) == 2 and i == 0:
            continue
        idx = np.argsort(clf.coef_[i] if len(clf.classes_) > 2 else clf.coef_[0])[::-1][:10]
        print(f"  {lab}: {', '.join(fitur[idx])}")

    # Perbandingan antar kandidat (proporsi label, bukan kesimpulan kemenangan)
    print("\n== Proporsi sentimen per kandidat (jumlah komentar dan persen) ==")
    tabel = (pd.crosstab(df["kandidat"], df["label"], normalize="index") * 100).round(1)
    tabel["n_komentar"] = df.groupby("kandidat").size().values
    print(tabel.to_string())
    print("\nCatatan: hasil terbatas pada sampel yang dikumpulkan dan bias sumber (lihat laporan, bagian keterbatasan).")
