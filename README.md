# Tugas Kelompok 3 — Kecerdasan Buatan (FST UNPRI)
**Anggota:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)

## Ringkasan status

| Tugas | Status | Bukti dan catatan |
|---|---|---|
| TP2 Responsible AI | **Selesai—dataset publik** | Audit pada UCI Adult (32.561 baris), stabil pada 5 seed; hasil diuji dan dilaporkan sebagai latihan, bukan keputusan nyata. |
| TP3 BigQuery | **EDA dan radar selesai—konteks UMKM belum divalidasi** | Q1–Q9 dijalankan pada dataset publik TheLook. Lima insight, issue missingness, duplikat, timestamp, dan 5C+1 telah diisi. Skor 19/30; data siap untuk latihan tetapi belum siap untuk model produksi UMKM. |
| TP4 Supervised | **Pipeline selesai—data nyata belum tersedia** | Skrip menghasilkan model, hasil cross-validation, hold-out, confusion matrix, dan app Streamlit pada `data_akademik_simulasi.csv`. Hasil simulasi tidak boleh disajikan sebagai hasil mahasiswa nyata. |
| TP5 Unsupervised | **Selesai—data simulasi** | Output pada 20 pelanggan simulasi: K=3, silhouette 0,809, ARI 1,0. Interpretasi dibatasi pada data simulasi. |
| TP7 NLP Sentimen | **119 data diproses—sumber/pelabel belum diverifikasi** | `data_komentar_kelompok.csv` mencapai akurasi 0,86 dan F1-macro 0,86 pada 5-fold CV. Sumber pengumpulan, nama/kode pelabel, inter-rater agreement, dan persetujuan platform tetap wajib dicatat sebelum pengumpulan. |
| TP8 Fuzzy | **Selesai—asumsi parameter didokumentasikan** | 27 aturan, hasil uji input (80,75,85) = 82,56 dengan kategori Baik. Parameter didasarkan asumsi yang perlu divalidasi pakar atau data. |

## Penting: apa arti “data simulasi/sintetik”

* TP4 menggunakan data akademik buatan agar pipeline dapat diuji tanpa nama atau identitas mahasiswa nyata.
* TP5 menggunakan data pelanggan simulasi yang sudah ada dalam folder proyek.
* TP7 memakai 119 komentar yang diberikan kelompok. Keaslian sumber, consent, dan kesepakatan pelabel belum dapat dibuktikan dari data yang diberikan.
* TP3 menggunakan dataset publik TheLook untuk melatih proses EDA; dataset itu bukan data kedai kopi UMKM dan tidak dapat menggantikan hasil wawancara.

## Cara menjalankan

```bash
# Dependensi
python -m pip install scikit-learn pandas numpy matplotlib scipy fairlearn streamlit joblib Sastrawi

# TP2
cd TP2_responsible_ai
python audit_fairness.py

# TP3
cd ../TP3_bigquery_problem_framing
python radar_kesiapan_data.py

# TP4
cd ../TP4_supervised
python buat_data_contoh.py
python train_compare.py data_akademik_simulasi.csv --target Status --drop NIM
streamlit run app_streamlit.py

# TP5
cd ../TP5_unsupervised
python latihan_TP5.py data_pelanggan_contoh.csv

# TP7
cd ../TP7_nlp_sentimen
python sentimen_pipeline.py data_komentar_kelompok.csv

# TP8
cd ../TP8_fuzzy
python fuzzy_spk_kinerja.py
```

## Artefak TP4

* `data_akademik_simulasi.csv`
* `hasil_perbandingan.csv`
* `holdout_metrics.json`
* `confusion_matrix.png`
* `model_terbaik.joblib`
* `meta_fitur.json`

## Artefak TP7

* `data_komentar_kelompok.csv`
* `panduan_labeling.md`
* `laporan_TP7.md`

## Langkah kelompok sebelum dikumpulkan

1. Jalankan Q1–Q9 TP3 pada BigQuery Console menggunakan akun Google Cloud kelompok dan isi angka serta skor final.
2. Minta izin dan kumpulkan data akademik anonim yang sah untuk TP4; hapus NIM dan identitas pengguna sebelum analisis.
3. Verifikasi sumber 119 komentar TP7, catat metode pengumpulan, pelabel, dan kesepakatan antar-pelabel.
4. Deploy TP4 ke Streamlit Community Cloud atau platform lain; jangan menyebut hasil simulasi sebagai performa mahasiswa nyata.
5. Catat tanggal eksekusi, versi skrip, parameter, dan bukti output saat presentasi atau pengumpulan.

## Catatan integritas

Tidak ada klaim angka yang dibuat tanpa bukti. Klaim “85% bias”, “85% kegagalan AI”, atau rumusan tiga level EU AI Act tidak dicantumkan karena sumber primer belum berhasil diverifikasi.
