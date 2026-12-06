# TP3 — AI Problem Framing, EDA, dan Kesiapan Data (BigQuery)

**Kelompok 3:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)
**Mata kuliah:** Kecerdasan Buatan / AI — S1 Sistem Informasi, FST UNPRI  
**Dosen:** Prof. Poltak Sihombing, Ph.D

> **Status dokumen:** EDA Q1–Q9 sudah diisi dari hasil BigQuery pada dataset publik `bigquery-public-data.thelook_ecommerce.orders`. Nilai yang ditandai **[ASUMSI—WAJIB VALIDASI]** tetap harus diverifikasi melalui wawancara pemilik UMKM. Skor total 19/30 berarti dataset publik siap sebagai latihan, tetapi belum siap sebagai data produksi untuk model permintaan kedai kopi.

## 1. Problem Framing Canvas

### Langkah 1 — Business problem (format SMART)

Menurunkan proporsi bahan baku yang terbuang akibat kedaluwarsa di kedai kopi X dari **[ASUMSI—WAJIB VALIDASI: 12% dari total pembelian bahan]** menjadi **kurang dari 6%** dalam **90 hari** setelah sistem prediksi mulai digunakan.

Baseline yang diperiksa adalah metode pemesanan mingguan saat ini. TARGET: –50% pemborosan bahan (12% → <6%).

### Langkah 2 — Stakeholder dan keputusan

| Elemen | Rincian |
|---|---|
| Pemilik proses | Pemilik atau manajer kedai kopi |
| Pengguna output | Pemilik, staf kasir, dan staf pengadaan |
| Keputusan | Jumlah susu, biji kopi, roti, dan bahan lain yang dipesan untuk minggu berikutnya |
| Jadwal keputusan | Setiap Minggu pukul 20.00–21.00 WIB untuk periode Senin–Minggu berikutnya |
| Dampak stok kurang | Kehilangan penjualan dan kepuasan pelanggan: **[ASUMSI—WAJIB VALIDASI: Rp300.000/minggu]** |
| Dampak stok berlebih | Penurunan kualitas dan bahan kedaluwarsa: **[ASUMSI—WAJIB VALIDASI: Rp450.000/minggu]** |
| Keputusan manusia | Sistem hanya memberi rekomendasi; pemilik mempertimbangkan promo, acara lokal, cuaca, dan stok di gudang |

### Langkah 3 — Terjemahan ke masalah AI

| Elemen | Pilihan |
|---|---|
| Jenis tugas | **Regresi** |
| Tujuan prediktif | Memprediksi jumlah porsi setiap menu per hari |
| Fitur awal | Hari dalam minggu, tanggal, jam transaksi, status hari libur/promo, cuaca ringkas, tren 7/28 hari, dan permintaan minggu sebelumnya |
| Output | Jumlah porsi menu yang diperkirakan terjual; dikonversi ke kebutuhan bahan melalui resep standar |
| Alternatif | Klasifikasi biner “tambahan stok perlu/tidak perlu”, tetapi alternatif ini tidak memberi estimasi jumlah |

### Langkah 4 — Data dan label

* **Unit analisis:** satu menu pada satu hari.
* **Target/label:** total porsi menu terjual pada hari tersebut.
* **Jendela data:** [ASUMSI—WAJIB VALIDASI: minimal 6 bulan; ideal 12 bulan untuk menangkap musiman].
* **Sumber:** POS kasir; promo; kalender libur; cuaca; stok awal dan stok akhir untuk evaluasi pemborosan (bukan sebagai fitur model prediktif).
* **Kolom inti:** `tanggal`, `menu_id`, `nama_menu`, `jumlah_porsi`, `promo`, `hari_libur`, `cuaca`, `waktu_pesan`, serta `id_transaksi` yang tidak disertakan saat modeling.
* **Split waktu:** latih pada periode lebih awal, validasi pada periode berikutnya, dan uji pada periode terbaru. Jangan mengacak baris agar tidak terjadi leakage waktu.
* **Leakage:** jangan menggunakan `stok_akhir`, pembatalan setelah prediksi, atau bahan terbuang sebagai fitur.

### Langkah 5 — Metrik sukses

**Metrik teknis:** MAE harian per menu dan, jika volume tidak seimbang, MAE tertimbang atau WAPE.

**Baseline:** prediksi sama dengan penjualan pada hari yang sama dari minggu sebelumnya.

**Kriteria go-live:**

1. AI lebih baik daripada baseline pada data uji;
2. batas bawah prediksi disesuaikan agar risiko stok kurang tetap dapat diterima; dan
3. simulasi pembelian menunjukkan persentase pemborosan target menurun.

**Metrik bisnis:** persentase bahan kedaluwarsa turun dari **[ASUMSI—WAJIB VALIDASI: 12%]** menjadi **<6%** dalam 90 hari.

Akurasi teknis tidak cukup; keberhasilan juga memerlukan penerapan rekomendasi dalam proses pembelian mingguan.

### Langkah 6 — Batasan dan risiko

* **Biaya:** batasi BigQuery dengan dry run, partition, filter tanggal, dan batas scan harian.
* **Privasi:** data pelanggan tidak diperlukan. Jika tersedia nomor telepon atau nama, hapus atau masking sebelum penyimpanan analitik sesuai UU PDP No. 27/2022.
* **Waktu:** prediksi harus tersedia paling lambat sebelum rapat pembelian Minggu malam.
* **Operasi:** ada hasil minimarket menu, promo mendadak, item baru, dan perubahan resep yang dapat menurunkan performa.
* **Kualitas:** antrean POS, transaksi dibatalkan, dan jam operasional yang tidak konsisten memerlukan aturan pembersihan.
* **Keamanan:** akses BigQuery dibatasi dengan IAM, service account khusus, dan log penggunaan.

**Jenis masalah AI:** Regresi permintaan.

**Mengapa AI diperlukan (dan kapan tidak):** AI hanya layak bila terbukti mengalahkan baseline “sama dengan minggu lalu” pada data uji. Jika tidak, sistem tetap memakai aturan sederhana dan menganalisis perubahan fitur sebagai iterasi berikutnya.

## 2. Eksplorasi Data di BigQuery

Dataset latihan: `bigquery-public-data.thelook_ecommerce.orders` dengan join ke tabel `users` untuk insight geografis. Dataset ini **bukan data kedai kopi** dan hanya dipakai untuk melatih proses EDA serta problem framing.

Query lengkap tersedia di `eda_thelook_orders.sql` (Q1–Q9). Jalankan di BigQuery Console, ekspor hasil, lalu isi tabel berikut. JANGAN mengarang angka dari perkiraan.

| # | Insight / temuan | Query | Angka hasil | Implikasi bisnis |
|---|---|---|---|---|
| 1 | Dataset berisi 124.439 pesanan unik dari 80.007 pengguna dan mencakup rentang sekitar 2.884 hari, dari 13 Januari 2019 hingga 6 Desember 2026. | Q1 | `124.439` baris; `124.439` order unik; `80.007` user unik; rentang `2019-01-13`–`2026-12-06`; `2.884` hari. | Rentang panjang mendukung analisis tren dan musiman, tetapi data tersebut adalah dataset publik dan bukan data aktual kedai kopi UMKM. |
| 2 | Nilai `returned_at` paling sering kosong, yaitu 112.130 dari 124.439 pesanan atau 90,11%. Kolom `delivered_at` juga kosong pada 64,91%, sedangkan `shipped_at` kosong pada 34,96%. | Q2 | `returned_at`: `112.130`/`124.439` (`90,11%`); `shipped_at`: `43.507`/`124.439` (`34,96%`); `delivered_at`: `80.779`/`124.439` (`64,91%`). | Missingness pada tahap proses tidak boleh diartikan sebagai kesalahan input tanpa memeriksa makna status; kolom proses yang memiliki banyak NULL perlu excluded atau dikonversi menjadi indikator tahap, bukan dipakai sebagai angka biasa. |
| 3 | Status paling dominan adalah `Shipped` sebanyak 37.272 pesanan (29,95%), diikuti `Complete` 31.351 (25,19%) dan `Processing` 25.010 (20,10%). Status `Returned` hanya 12.309 pesanan (9,89%). | Q3 | `Shipped`: 37.272 (29,95%); `Complete`: 31.351 (25,19%); `Processing`: 25.010 (20,10%); `Cancelled`: 18.497 (14,86%); `Returned`: 12.309 (9,89%). | Status tidak seimbang, sehingga analisis pengembalian atau ketepatan proses harus mempertimbangkan jumlah sampel dan proporsi kelas. Status yang belum selesai juga perlu dipisahkan dari pesanan yang benar-benar selesai saat menghitung fulfillment. |
| 4 | Jumlah pesanan menunjukkan tren kenaikan kuat dari 10 pesanan pada Januari 2019 menjadi puncak 6.456 pesanan pada November 2026. Bulan terendah adalah Januari 2019 dengan 10 pesanan; November 2026 merupakan puncak tertinggi. Desember 2026 baru tercatat 4.583 pesanan, tetapi Januari–Desember tidak sepenuhnya setara karena periode berakhir pada 6 Desember 2026. | Q4 | Bulan terendah: Januari 2019 (`10` pesanan). Bulan tertinggi: November 2026 (`6.456` pesanan). Desember 2026: `4.583` pesanan. | Tren pertumbuhan dan lonjakan tahunan harus diperhatikan saat membandingkan bulan, khususnya periode terkini yang belum lengkap. Pemodelan permintaan sebaiknya memakai split waktu dan mempertimbangkan musiman serta pertumbuhan jangka panjang. |
| 5 | Sebanyak 87.139 pesanan (70,03%) hanya berisi satu item, sedangkan pesanan dua item mencapai 24.724 (19,87%). Keranjang dengan tiga atau empat item relatif jarang, masing-masing 6.246 (5,02%) dan 6.330 (5,09%). Untuk insight pengembalian, persentase tertinggi adalah South Korea (10,54%; 710 dari 6.737 pesanan), diikuti Spain (10,08%; 507 dari 5.029) dan United States/Brasil (masing-masing 10,02%). | Q5 dan Q8 | Q5: 1 item 87.139 (70,03%), 2 item 24.724 (19,87%), 3 item 6.246 (5,02%), 4 item 6.330 (5,09%). Q8: South Korea 10,54%; Spain 10,08%; United States 10,02%; Brasil 10,02%; China 9,93%; sisanya pada tabel hasil. | Mayoritas transaksi bersifat keranjang kecil, sehingga strategi pengadaan harus berorientasi pada item tunggal. Tingkat pengembalian antar-negara relatif berdekatan; South Korea tertinggi tetapi selisih dari negara terendah pada daftar hanya 1,36 poin persentase, sehingga perlu investigasi proses dan ukuran sampel sebelum menyimpulkan perbedaan negara. |

### Cara pengisian dan bukti EDA

1. Jalankan `SELECT column_name, data_type ...` untuk memverifikasi skema; dokumentasikan nama tabel aktual.
2. Jalankan Q1–Q8 satu per satu dengan **Dry Run** terlebih dahulu.
3. Ekspor hasil atau screenshot **judul kolom, rentang waktu, dan jumlah baris** sebagai bukti.
4. Gunakan angka persentase dengan pembilang dan penyebut, misalnya $\text{persen}=\frac{jumlah}{total}\times100$.
5. Untuk setiap insight tulis: (a) pola hasil, (b) bukti angka, dan (c) tindakan yang direkomendasikan.

**Data quality issue (wajib 1):** Q2 menemukan missingness tinggi pada kolom proses pesanan: `returned_at` kosong pada 112.130 baris (90,11%), `delivered_at` kosong pada 80.779 baris (64,91%), dan `shipped_at` kosong pada 43.507 baris (34,96%). NULL pada tahap proses dapat berarti pesanan belum mencapai tahap itu, tetapi harus diperiksa bersama status pesanan sebelum diperlakukan sebagai kesalahan input. Sebaiknya buat indikator tahapan seperti `is_returned`, `is_delivered`, dan `is_shipped`, lalu pisahkan atau koreksi nilai yang bertentangan dengan status serta normalisasi zona waktu secara konsisten.

**Hasil Q6 — urutan timestamp:** Tidak ditemukan baris dengan urutan waktu tidak logis pada 124.439 pesanan: `jumlah_janggal = 0` atau `0,0%`. Bukti ini mendukung konsistensi urutan `created_at → shipped_at → delivered_at → returned_at`, meskipun pemeriksaan masih perlu diperluas untuk timestamp yang sama, zona waktu, dan status yang bertentangan.

**Hasil Q7 — duplikat `order_id`:** Dari 124.439 baris dan 124.439 `order_id` unik, tidak ditemukan duplikat; `jumlah_duplikat = 0` atau `0,0%`. Bersama hasil Q6, bukti ini mendukung dimensi Correct untuk identitas pesanan dan urutan timestamp pada data publik.

**Hasil Q9 — nilai tidak valid:** Pada 124.439 pesanan, tidak ditemukan `num_of_item` NULL, negatif, atau nol; `status` juga tidak kosong, dan hanya terdapat lima nilai status unik. Bukti ini mendukung kebenaran kategori item dan kelengkapan kolom status, meskipun missingness tahap pengiriman pada Q2 tetap perlu dipisahkan berdasarkan makna lifecycle.

## 3. Kesiapan Data — 5C+1

Penilaian berikut membedakan kualitas dataset publik TheLook dengan kesiapan untuk kasus UMKM target. Dataset publik memiliki bukti teknis yang kuat, tetapi **belum menggantikan data POS, biaya pemborosan, dan target permintaan kedai kopi**.

| Dimensi | Skor | Alasan dan bukti |
|---|---:|---|
| Complete (kelengkapan, target >95%) | 2 | Data pesanan inti lengkap dalam banyak kolom, tetapi banyak timestamp tahap kosong: `returned_at` 90,11%, `delivered_at` 64,91%, dan `shipped_at` 34,96%. Target UMKM yang sebenarnya dan label permintaan per menu belum tersedia. |
| Consistent (format tanggal, satuan, zona waktu) | 3 | Q6 menemukan 0 timestamp janggal dan nilai item/status terdefinisi konsisten. Namun zona waktu final, konvensi unit item, dan pemetaan status terhadap proses UMKM belum didokumentasikan; semua bukti berasal dari dataset publik. |
| Correct (nilai valid, tidak ada duplikat) | 5 | Q6 tidak menemukan urutan timestamp janggal, Q7 menemukan 0 duplikat `order_id`, dan Q9 menemukan 0 item NULL/negatif/nol serta 0 status NULL. |
| Current (kesegaran data) | 4 | Q1 mencatat tanggal maksimum 6 Desember 2026 dan rentang 2.884 hari. Untuk latihan ini data cukup segar, tetapi bukan data operasional UMKM mingguan dan tren November–Desember 2026 perlu mempertimbangkan bulan Desember yang belum lengkap. |
| Compliant (UU PDP, masking PII) | 4 | Pada query utama, analisis menggunakan `order_id`, `status`, timestamp, item, dan negara tanpa menampilkan nama atau identitas pelanggan. Data pengguna dijoin hanya untuk negara pada Q8. Namun UU PDP perlu validasi formal, purpose limitation, dan kontrol akses untuk data UMKM sesungguhnya. |
| Contextual (kamus data tersedia) | 1 | Skema dan beberapa makna status dapat dilihat, tetapi belum ada kamus data UMKM, definisi target pemborosan, resep bahan, biaya stok, unit porsi, atau data POS. Dataset TheLook bukan konteks kedai kopi Medan dan tidak bisa memvalidasi asumsi bisnis. |
| **Total** | **19/30** | **SIAP sebagai data latihan, BELUM SIAP sebagai data produksi untuk model permintaan UMKM** |

Ambang keputusan: skor minimum **18/30**. Jika skor final kurang dari 18, perbaikan wajib dimulai dari dimensi skor terendah.

**Rekomendasi awal:**

1. **Complete:** tentukan definisi data porsi, tingkatkan kelengkapan pencatatan POS, dan laporkan missing rate.
2. **Consistent:** gunakan `TIMESTAMP`/UTC pada BigQuery atau normalisasi ke WIB; tetapkan satuan porsi dan format status.
3. **Correct:** buat rule untuk duplikat `order_id`, urutan timestamp, angka negatif, dan menu tidak dikenal.
4. **Current:** tetapkan SLA pembaruan mingguan dan catat tanggal pembaruan terakhir.
5. **Compliant:** minimalkan PII, lakukan masking, dan dokumentasikan kontrol akses.
6. **Contextual:** wawancarai pemilik, susun kamus data, dan validasi semua nilai asumsi.

### Radar chart

Jalankan dari folder TP3:

```bash
python radar_kesiapan_data.py
```

Ubah nilai pada dictionary `SKOR` agar sama persis dengan tabel penilaian final, lalu simpan gambar `radar_kesiapan_data.png` sebagai lampiran.

## 4. Daftar Referensi

1. Google Cloud, “BigQuery Documentation,” https://cloud.google.com/bigquery/docs.
2. Google Cloud, “The Look E-commerce Public Dataset,” https://console.cloud.google.com/marketplace/product/bigquery-public-data/thelook-ecommerce.
3. Republik Indonesia, Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi.
4. Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly Media.

> Angka “85% proyek AI gagal” atau klaim serupa tidak dicantumkan karena sumber primer tidak ditemukan pada materi kelompok. Klaim tersebut sebaiknya tidak dipakai dalam laporan kecuali sumber asal dapat diverifikasi.

