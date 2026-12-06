# TP7 — Analisis Sentimen Opini Publik tentang Calon Presiden (Bahasa Indonesia)

Kelompok 3: Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)

> **Status data:** Laporan menggunakan 119 komentar yang diserahkan/diberi label oleh kelompok pada `data_komentar_kelompok.csv`. Sebelum dikumpulkan, kelompok wajib mencatat sumber pengumpulan dan identitas/kode pelabel. Laporan tidak boleh menyatakan bahwa seluruh komentar berasal dari platform publik bila sumbernya belum diverifikasi.

## 1. Pendahuluan

Tujuan: mengukur sentimen terhadap tiga kandidat yang dianonimkan sebagai Kandidat A, B, dan C, serta menilai kata kunci yang menentukan sentimen. Laporan bersifat netral dan tidak mendukung atau menjatuhkan kandidat mana pun.

## 2. Pengumpulan dan etika data

**Jumlah data:** 119 komentar.

| Kandidat | Jumlah |
|---|---:|
| Kandidat A | 40 |
| Kandidat B | 40 |
| Kandidat C | 39 |

**Sumber:** `data_komentar_kelompok.csv` berisi data yang diberikan kelompok untuk pengerjaan TP7. Sumber platform atau asal pengumpulan harus ditulis sebelum dikumpulkan, misalnya nama portal, platform media sosial, periode pengambilan, atau metode survei.

**Izin dan ketentuan platform:** belum dicantumkan dalam data yang diberikan. Kelompok wajib memeriksa dan mencatat ketentuan platform serta menghapus data yang tidak boleh digunakan.

**Anonimisasi:** Data yang dipakai hanya berisi ID acak, kandidat anonim, komentar, dan label. Tidak ada nama akun, foto profil, nomor telepon, atau tautan profil dalam file analisis.

**Konten yang dibuang:** jumlah komentar yang mengandung ujaran kebencian atau hoaks tidak tersedia dari data mentah. Wajib diisi hasil pemeriksaan etika sebelum laporan dikumpulkan.

**Keterbatasan sumber:** Label per kandidat sangat seimbang (13–14 komentar pada masing-masing tiga label). Pola ini sangat seragam dan tidak lazim bagi komentar publik yang diambil apa adanya. Karena itu, hasil tidak boleh digeneralisasi sebagai opini publik.

## 3. Pra-pemrosesan

Tahap: case folding, cleaning (link, mention, simbol, dan angka), tokenizing, stopword removal, dan stemming dengan Sastrawi. Kata negasi `tidak`, `tak`, `bukan`, `belum`, `tanpa`, `jangan`, `gak`, `ga`, `nggak`, dan `enggak` dipertahankan.

Contoh:

* “Saya tidak puas dengan beberapa keputusan politiknya” → “tidak puas keputusan politik”
* “Kandidat ini tidak mengecewakan” → “kandidat tidak kecewa”

## 4. Pelabelan

Pelabelan mengikuti `panduan_labeling.md`:

* **Positif:** pujian, dukungan, atau penilaian baik.
* **Negatif:** kritik, kekecewaan, atau penilaian buruk.
* **Netral:** fakta atau informasi tanpa penilaian.

**Distribusi label:** negatif 39, netral 39, positif 41.

Nama atau kode pelabel dan hasil kesepakatan dua pelabel belum tersedia dalam data yang diberikan. Pada versi final, kelompok perlu mencatat:

* siapa atau kode siapa yang melabeli,
* berapa komentar yang dilabeli dua orang,
* persentase kesepakatan antar-pelabel,
* dan cara menyelesaikan kasus yang berbeda.

## 5. Model

Fitur: TF-IDF unigram dan bigram dengan `ngram_range=(1,2)`, `min_df=2`, dan `sublinear_tf=True`.

Klasifikasi: Logistic Regression dengan `class_weight="balanced"` dan `max_iter=1000`.

Evaluasi: 5-fold stratified cross-validation dengan `random_state=42`.

## 6. Hasil

### Performa klasifikasi

Akurasi keseluruhan: **0,86**. Dari 119 komentar, model berhasil memprediksi 102 komentar dengan benar dan 17 salah.

| Label | Precision | Recall | F1-score | Jumlah |
|---|---:|---:|---:|---:|
| Negatif | 0,88 | 0,92 | 0,90 | 39 |
| Netral | 0,85 | 0,90 | 0,88 | 39 |
| Positif | 0,84 | 0,76 | 0,79 | 41 |

F1-macro: **0,86**.

### Confusion matrix

Baris adalah label asli dan kolom adalah prediksi model:

| Asli \ Prediksi | Negatif | Netral | Positif |
|---|---:|---:|---:|
| Negatif | 36 | 1 | 2 |
| Netral | 0 | 35 | 4 |
| Positif | 5 | 5 | 31 |

Kesalahan terbanyak terjadi pada kelas positif: 10 dari 41 komentar positif salah diklasifikasikan. Lima diprediksi negatif dan lima diprediksi netral.

### Kata penentu tiap label

* **Negatif:** kurang, belum, banyak, kecewa, tidak, yakin, ragu, buat, kerja, mampu.
* **Netral:** kandidat, kandidat pernah, pernah, jumlah, kenal, politik, kandidat milik, punya, kandidat punya, sedang.
* **Positif:** moga, mampu, baik, indonesia, bagus, cukup, rakyat, bawa, mudah, sangat.

Kata penentu netral didominasi kata umum dan frasa yang berulang dari data, misalnya “kandidat”, “pernah”, “jumlah”, dan “politik”. Ini menunjukkan model dapat belajar dari pola kalimat, bukan hanya makna sentimen.

### Proporsi sentimen per kandidat

| Kandidat | Negatif | Netral | Positif | Total |
|---|---:|---:|---:|---:|
| Kandidat A | 32,5% | 32,5% | 35,0% | 40 |
| Kandidat B | 32,5% | 32,5% | 35,0% | 40 |
| Kandidat C | 33,3% | 33,3% | 33,3% | 39 |

Sebaran sentimen hampir identik antar-kandidat. Perbedaan di data ini tidak dapat dipakai sebagai bukti preferensi atau elektabilitas.

## 7. Analisis kesalahan

Dari 119 komentar, terdapat 17 kesalahan klasifikasi:

* 10 kesalahan berasal dari kelas positif: 5 diprediksi negatif dan 5 diprediksi netral.
* Pada kelas negatif, 1 komentar diprediksi netral dan 2 diprediksi positif.
* Pada kelas netral, 4 komentar diprediksi positif.

Dugaan penyebab awal:

* TF-IDF tidak memahami konteks panjang atau makna negasi secara utuh.
* Banyak komentar memakai pola kalimat yang sama sehingga kata khusus sentimen tidak cukup dibedakan.
* Kata campuran seperti “tidak”, “belum”, atau “kurang” dapat muncul pada kalimat yang panjang dan membingungkan model.

Dugaan ini perlu diuji pada data asli dan bukan disajikan sebagai hasil eksperimen terpisah.

## 8. Keterbatasan

* Sumber 119 komentar belum terbukti berasal dari komentar publik. Jangan menyebut hasil ini sebagai hasil scraping jika data dibuat atau dikumpulkan dengan cara lain.
* Sebaran 13–14 komentar per label pada setiap kandidat hampir sama persis dan sangat tidak wajar sebagai sampel komentar publik apa adanya.
* Kalimat memakai pola yang sangat seragam, sehingga model berisiko belajar pola format, bukan sentimen masyarakat.
* Nama pelabel dan kesepakatan antar-pelabel belum tersedia.
* TF-IDF tidak menangani sarkasme dan negasi kompleks secara mendalam.
* Hasil tidak menggambarkan elektabilitas atau opini publik secara nasional.
* Ukuran 119 komentar masih terbatas dibandingkan pengambilan minimal yang lebih representatif.

## 9. Kesimpulan

Pada dataset 119 komentar yang diberikan, pipeline TF-IDF + Logistic Regression mencapai akurasi 0,86 dan F1-macro 0,86. Kelas negatif memiliki performa paling baik (F1 0,90), sedangkan kelas positif memiliki performa terendah (F1 0,79).

Namun hasil tidak dapat dipakai sebagai perbandingan elektabilitas atau opini publik karena sumber, prosedur pengumpulan, identitas pelabel, dan kesepakatan antar-pelabel belum tercatat. Langkah lanjutan adalah memverifikasi sumber, melabeli dengan dua pelabel, menghitung kesepakatan, dan mengumpulkan sampel yang lebih beragam.

## 10. Artefak

* `sentimen_pipeline.py`
* `panduan_labeling.md`
* `data_komentar_kelompok.csv`

## 11. Referensi

1. Pang, B., & Lee, L. (2008). Opinion Mining and Sentiment Analysis. *Foundations and Trends in Information Retrieval*, 2(1–2), 1–135.
2. Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient Estimation of Word Representations in Vector Space. *arXiv:1301.3781*.
3. Sastrawi: https://github.com/har07/Sastrawi
4. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
