# TP5 — Latihan Unsupervised Learning
**Kelompok 3:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)
**Mata kuliah:** Machine Learning — S1 Sistem Informasi, FST UNPRI · Dosen: Prof. Poltak Sihombing, Ph.D

> **Catatan data:** Latihan ini memakai `data_pelanggan_contoh.csv`, yaitu **data simulasi 20 pelanggan** yang dibuat oleh `buat_data_contoh.py`. Angka di bawah adalah hasil skrip di data itu, bukan temuan dari data nyata. Ganti dengan data kelompok bila tersedia, lalu jalankan ulang `latihan_TP5.py`. Ulangi interpretasinya sesuai angka yang keluar.

## Soal 1 — Cluster 20 pelanggan dengan K=3 dan jelaskan tiap klaster dengan bahasa bisnis

Data memiliki tiga fitur: frekuensi beli per bulan, rata-rata belanja (ribu rupiah), dan lama menjadi pelanggan (bulan). Fitur distandardisasi dulu karena satuannya berbeda jauh. Tanpa standardisasi, belanja (ratusan) akan mendominasi jarak.

| Klaster | Jumlah | Frekuensi beli/bulan | Rata-rata belanja (ribu Rp) | Lama jadi pelanggan (bulan) | Penamaan usulan |
|---|---|---|---|---|---|
| 0 | 7 | 4,28 | 250 | 21,5 | **Pelanggan setia**: sering belanja, nilai sedang, sudah lama |
| 1 | 6 | 0,79 | 968 | 19,7 | **Pelanggan premium**: jarang belanja tetapi sekali belanja bernilai besar |
| 2 | 7 | 1,35 | 113 | 4,9 | **Pelanggan hemat / baru**: belanja kecil, relatif baru |

Cara menulis penjelasan untuk pimpinan (bukan rumus): sebutkan nama kelompok, ciri utama, dan tindakan yang disarankan. Misalnya, untuk klaster premium: *"Kelompok ini sedikit tetapi bernilai tinggi. Tindakan: program layanan personal dan penawaran eksklusif, bukan diskon massal."*

Kualitas klaster diukur dengan Silhouette score = **0,809** untuk K=3. Nilai mendekati 1 berarti klaster terpisah dengan baik.

## Soal 2 — Baca dendrogram dan tentukan K dengan alasan

Hasil Hierarchical clustering (metode Ward, jarak Euclidean pada data terstandardisasi) ditampilkan di `dendrogram.png`. Tinggi tiga penggabungan terakhir adalah 1,46 → 7,42 → 7,63.

Garis potong dipilih di area dengan **selisih tinggi terbesar** antara dua penggabungan. Selisih ini sebesar 5,96, antara 1,46 dan 7,42. Pemotongan di mana pun dalam rentang itu menghasilkan **3 klaster**. Karena rentang itu lebar, kesimpulan K=3 cukup stabil dan tidak bergantung pada satu titik potong.

Hasil K-Means dan Hierarchical untuk K=3 cocok persis (Adjusted Rand Index = 1,0). Dua metode yang berbeda cara kerjanya menemukan struktur yang sama.

Elbow dan Silhouette juga mendukung K=3: inertia turun tajam sampai K=3 lalu melandai, dan silhouette tertinggi di K=3 (0,809). Pada K=4 silhouette turun ke 0,714.

## Soal 3 — Kapan PCA dipakai sebelum clustering, dan kapan tidak perlu?

**PCA dipakai sebelum clustering ketika:**
- Fitur banyak (puluhan atau ratusan) dan sebagian saling berkorelasi, sehingga informasinya berulang.
- Ada noise pada banyak fitur yang tidak membawa struktur klaster.
- Ingin memvisualisasikan klaster dalam 2D.

**PCA tidak perlu ketika:**
- Fitur sedikit dan masing-masing bermakna bagi bisnis, seperti tiga fitur pada latihan ini. Mereduksi 3 menjadi 2 dimensi hanya mengurangi interpretabilitas tanpa manfaat yang sepadan.
- Klaster justru terpisah pada arah variansi kecil. PCA mempertahankan variansi terbesar, dan arah itu belum tentu yang membedakan klaster. Risikonya, klaster tersembunyi malah terbuang.
- Tujuan utama adalah menjelaskan hasil ke pengguna non-teknis lewat fitur asli.

Pada data ini, PC1 dan PC2 menjelaskan 97,7% variansi (PC3 hanya 2,3%). Dua komponen cukup untuk visualisasi, tetapi untuk klaster dengan tiga fitur kami tetap memakai fitur asli agar interpretasi tetap langsung.

## Refleksi (opsional, dari slide penutup)

Dari empat topik, kelompok kami ingin mendalami **K-Means dan evaluasi klaster** untuk proyek akhir, karena paling langsung bisa diterapkan pada segmentasi pelanggan dan mudah dijelaskan ke pengguna non-teknis.

---
**Cara menjalankan:**
```bash
python3 buat_data_contoh.py          # opsional, hanya jika memakai data simulasi
python3 latihan_TP5.py data_pelanggan_contoh.csv
```
Output: `elbow.png`, `dendrogram.png`, `hasil_klaster.csv`.
