# TP2 — Responsible AI: Audit Fairness dan Model Card
**Kelompok 3:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)
**Mata kuliah:** Responsible AI — S1 Sistem Informasi, FST UNPRI · Dosen: Prof. Poltak Sihombing, Ph.D

> **Status:** Selesai. Angka berasal dari menjalankan `audit_fairness.py` pada dataset UCI Adult (diambil dari paket `shap`, 32.561 baris, 12 fitur).

## 1. Pilihan model dan dataset
Kami memilih **UCI Adult Income** (Becker & Kohavi, 1996), dataset publik untuk memprediksi apakah pendapatan seseorang di atas USD 50.000 per tahun. Dataset ini dipakai karena sudah umum dalam penelitian fairness dan atribut sensitifnya (jenis kelamin) jelas.

Model dibuat dengan regresi logistik sebagai baseline yang mudah dijelaskan. Pembagian data 70% latih dan 30% uji dengan `random_state=42`.

Pilihan konteks ini penting: dataset Adult **bukan** dataset kredit atau rekrutmen, dan model ini **tidak boleh dipakai** untuk keputusan terhadap orang sungguhan. Ia hanya untuk latihan audit.

## 2. Hasil audit fairness (atribut sensitif: jenis kelamin)

| Metrik | Nilai | Ambang ideal | Interpretasi |
|---|---|---|---|
| Akurasi keseluruhan | 0,855 | — | Pada data uji 30% (9.769 baris) |
| Selection rate, Laki-laki | 0,255 | — | Proporsi diprediksi >50K |
| Selection rate, Perempuan | 0,088 | — | Proporsi diprediksi >50K |
| Demographic Parity Difference | 0,167 | 0 | Selisih selection rate |
| Demographic Parity Ratio | 0,345 | 1 (indikasi bias bila <0,80) | Rasio min/max, aturan four-fifths |
| Equalized Odds Difference | 0,069 | 0 | Selisih TPR dan FPR antar grup |

**Cara membaca:** Demographic parity mengukur apakah kelompok menerima hasil positif dengan proporsi sama. Equalized odds mengukur apakah kesalahan model (false positive dan false negative) juga sama. Kedua ukuran ini bisa bertentangan. Model yang memenuhi satu belum tentu memenuhi yang lain, dan pilihan metrik adalah keputusan etis, bukan hanya teknis.

**Temuan utama:** Model mendeteksi bias pada hasil. Perempuan diprediksi berpendapatan >50K dengan proporsi 8,8%, sedangkan laki-laki 25,5%. Rasio 0,345 jauh di bawah ambang 0,80, sehingga indikasi bias kuat menurut aturan four-fifths.

Pada Equalized Odds, selisih TPR kecil (0,575 perempuan vs 0,621 laki-laki), tetapi selisih FPR lebih besar (0,026 vs 0,095). Artinya model lebih jarang salah memberi label positif kepada perempuan, dan itu justru ikut menurunkan proporsi perempuan yang diprediksi positif.

**Stabilitas temuan:** Audit diulang dengan lima seed split (1, 7, 42, 100, 2026). Rasio demographic parity berkisar 0,27–0,35 dan selisihnya 0,167–0,192. Kesimpulan bias konsisten di semua seed.

**Catatan interpretasi:** Sebagian kesenjangan bisa mencerminkan perbedaan nyata dalam data historis (historical bias, sesuai materi). Audit ini menunjukkan ketidakadilan pada hasil, tetapi tidak otomatis membuktikan model salah secara statistik. Keputusan tentang penggunaannya tetap harus mempertimbangkan konteks etis.

## 3. Model Card (ringkasan satu halaman)

**Nama model:** Regresi logistik, prediksi pendapatan >50K (Adult), versi latihan kelompok 3.

**Penggunaan yang dimaksud (intended use):** Latihan audit fairness dan demonstrasi metrik. Bukan untuk keputusan kredit, rekrutmen, atau layanan publik.

**Penggunaan yang tidak dimaksud:** Menilai kelayakan kredit, gaji, atau kelayakan kerja seseorang. Menggunakan prediksi untuk memperlakukan individu berbeda.

**Data:** UCI Adult (bagian adult.data, 32.561 baris), data Sensus AS 1994. Data berasal dari Amerika Serikat, sehingga tidak mewakili populasi Indonesia.

**Performa:** Akurasi 0,855 dan AUC 0,907 pada data uji 30% (9.769 baris).

**Performa per grup:** Lihat tabel bagian 2.

**Keterbatasan:**
- Data dari sensus AS tahun 1994, tidak mencerminkan kondisi Indonesia hari ini.
- Hanya satu atribut sensitif (jenis kelamin) yang diaudit. Ras, usia, dan persilangan atribut belum diuji.
- Metrik dihitung pada satu pembagian data untuk tabel utama. Stabilitas sudah diuji di lima seed (lihat bagian 2), tetapi belum dengan interval kepercayaan formal.
- Fitur *Relationship* dan *Marital Status* berkorelasi dengan jenis kelamin, sehingga bias dapat masuk lewat fitur lain (proxy). Ini tidak dianalisis lebih jauh dalam tugas ini.
- Model regresi logistik sederhana, belum dibandingkan dengan model lain.

**Rekomendasi mitigasi (jika model akan dipakai):** Evaluasi ulang dengan data lokal, audit berkala tiap 3 bulan karena data bisa berubah (drift), dan pertimbangkan teknik mitigasi seperti threshold adjustment per grup dengan `ThresholdOptimizer` dari Fairlearn, lalu evaluasi dampaknya pada akurasi.

## 4. Rekomendasi mekanisme oversight

Materi kuliah membedakan tiga pola kontrol manusia: Human-in-the-Loop (HITL), Human-on-the-Loop (HOTL), dan Human-in-Command (HIC). Kami merekomendasikan pola yang berbeda untuk setiap fungsi dalam sistem:

| Fungsi sistem | Pola | Alasan |
|---|---|---|
| Keputusan akhir yang berdampak pada seseorang (persetujuan kredit, penerimaan) | **HITL** | Dampak tinggi dan sulit dibatalkan. Petugas wajib menyetujui setiap keputusan model dan wajib diberi informasi cukup (faktor yang memengaruhi skor) untuk menolak saran model. |
| Pemantauan rutin (dashboard distribusi keputusan per grup) | **HOTL** | Model berjalan otomatis, manusia memantau alert, misalnya bila selection rate antar grup berubah lebih dari ambang yang ditentukan. |
| Penetapan kebijakan dan batas risiko | **HIC** | Pimpinan menetapkan tujuan, ambang fairness yang dapat diterima, dan kewenangan menghentikan model. |

**Kenapa tidak HOTL untuk keputusan individu?** Materi memperingatkan automation bias, yaitu kecenderungan operator terlalu percaya saran AI. Pada keputusan yang berdampak langsung pada orang, manusia perlu aktif meninjau, bukan hanya memantau.

**Elemen pendukung yang wajib ada:** audit trail (siapa menyetujui apa dan kapan), tombol "tolak saran AI" yang mudah, pelatihan operator tentang automation bias, dan jalur banding bagi orang yang dirugikan.

## 5. Referensi
Sitasi di bawah disusun dari sumber yang kami kenal. **Sebelum dikumpulkan, cocokkan setiap DOI dan tahun di Google Scholar**.

1. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1. https://doi.org/10.6028/NIST.AI.100-1
2. Mitchell, M., Wu, S., Zaldivar, A., et al. (2019). Model Cards for Model Reporting. *Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT\*)*. https://doi.org/10.1145/3287560.3287596
3. Hardt, M., Price, E., & Srebro, N. (2016). Equality of Opportunity in Supervised Learning. *Advances in Neural Information Processing Systems (NeurIPS)*.
4. Angwin, J., Larson, J., Mattu, S., & Kirchner, L. (2016). *Machine Bias*. ProPublica.
5. Bird, S., Dudík, M., Edgar, R., et al. (2020). *Fairlearn: A toolkit for assessing and improving fairness in AI*. Microsoft Research Technical Report MSR-TR-2020-32.
6. Becker, B., & Kohavi, R. (1996). *Adult Data Set*. UCI Machine Learning Repository.
7. Arrieta, A. B., et al. (2020). Explainable Artificial Intelligence (XAI). *Information Fusion*, 58, 82–115.
8. U.S. Equal Employment Opportunity Commission. *Uniform Guidelines on Employee Selection Procedures*, 29 CFR §1607.4(D) (aturan four-fifths).
9. Republik Indonesia. *Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi*.

**Catatan untuk dosen/kelompok:** Materi kuliah menyebut "85% sistem AI menunjukkan bias" (MIT 2023) dan tiga level oversight sebagai bagian dari EU AI Act. Kami belum bisa memverifikasi klaim pertama dan belum menemukan rumusan tiga level tersebut secara eksplisit di teks pasal EU AI Act. Kami **tidak mengutipnya** sebagai fakta dalam laporan ini sampai sumbernya ditemukan.
