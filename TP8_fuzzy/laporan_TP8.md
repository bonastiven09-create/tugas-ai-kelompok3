# TP8 — Logika Fuzzy: SPK Penilaian Kinerja (Mamdani)
**Kelompok 3:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)

> **Catatan kasus:** Laporan ini memakai studi kasus **SPK Penilaian Kinerja** dari slide 11, dengan fungsi keanggotaan dan basis aturan yang kami tetapkan agar perhitungannya bisa diulang. Input contoh (80, 75, 85) sama dengan slide. Seluruh perhitungan dijalankan oleh `fuzzy_spk_kinerja.py`. Bila kelompok memilih kasus lain, ganti variabel, fungsi keanggotaan, dan basis aturan di skrip.

## 1. Kasus dan variabel
- **Input 1: Kedisiplinan** (0–100): kehadiran, ketepatan waktu, kepatuhan prosedur.
- **Input 2: Kualitas Kerja** (0–100): ketepatan hasil, jumlah revisi, kerapian.
- **Input 3: Kerja Sama** (0–100): respons dalam tim, pembagian tugas, penilaian rekan.
- **Output: Skor Kinerja** (0–100), dengan kategori Kurang, Cukup, Baik, dan Sangat Baik.

Ketiga input sebagian bersifat subjektif, sehingga logika fuzzy cocok: "agak disiplin" dan "cukup baik" sulit dinyatakan dengan batas tegas.

## 2. Fungsi keanggotaan
Semesta 0–100, dengan himpunan segitiga dan trapesium.

| Variabel | Label | Bentuk | Parameter |
|---|---|---|---|
| Disiplin, Kualitas, Kerja Sama | Rendah | trapesium | (0, 0, 30, 50) |
| | Sedang | segitiga | (40, 60, 80) |
| | Tinggi | trapesium | (60, 80, 100, 100) |
| Skor Kinerja | Kurang | trapesium | (0, 0, 30, 50) |
| | Cukup | segitiga | (30, 50, 70) |
| | Baik | segitiga | (50, 70, 90) |
| | Sangat Baik | trapesium | (70, 85, 100, 100) |

**Dasar penentuan batas:** Batas 60 dan 80 sebagai pusat Sedang dan Tinggi, serta 30 dan 50 sebagai batas Rendah, adalah **asumsi awal** dengan membagi skala 0–100 secara merata. Asumsi ini belum divalidasi dengan data historis atau pakar. Validasi perlu dilakukan sebelum sistem dipakai (lihat bagian 6).

## 3. Basis aturan (27 aturan IF-THEN)
Basis aturan lengkap mencakup setiap kombinasi level dari tiga input, yaitu 3 × 3 × 3 = 27 aturan. Output ditentukan dari total poin (Tinggi = 2, Sedang = 1, Rendah = 0):

| Total poin | Output |
|---|---|
| 6 | Sangat Baik |
| 4–5 | Baik |
| 2–3 | Cukup |
| 0–1 | Kurang |

Contoh tiga aturan dari basis lengkap:
- R27: IF Disiplin Tinggi AND Kualitas Tinggi AND Kerja Sama Tinggi THEN Sangat Baik
- R24: IF Disiplin Tinggi AND Kualitas Sedang AND Kerja Sama Tinggi THEN Baik
- R1: IF Disiplin Rendah AND Kualitas Rendah AND Kerja Sama Rendah THEN Kurang

Pengecekan: setiap kombinasi input dalam grid 0–100 (langkah 2) mengaktifkan minimal satu aturan. Jadi tidak ada situasi di mana sistem tidak memberi output. Basis lengkap ada di `fuzzy_spk_kinerja.py`.

## 4. Perhitungan (input: Disiplin 80, Kualitas 75, Kerja Sama 85)

**Langkah 1: Fuzzifikasi**

| Variabel | Nilai | Rendah | Sedang | Tinggi |
|---|---|---|---|---|
| Disiplin | 80 | 0,00 | 0,00 | 1,00 |
| Kualitas | 75 | 0,00 | 0,25 | 0,75 |
| Kerja Sama | 85 | 0,00 | 0,00 | 1,00 |

**Langkah 2: Inferensi (aturan yang aktif, α > 0)**

| Aturan | Kondisi | Perhitungan α (MIN untuk AND) | α | Output |
|---|---|---|---|---|
| R27 | Tinggi, Tinggi, Tinggi | min(1,00; 0,75; 1,00) | **0,75** | Sangat Baik |
| R24 | Tinggi, Sedang, Tinggi | min(1,00; 0,25; 1,00) | **0,25** | Baik |

Semua aturan lain memiliki α = 0 karena ada input yang berderajat 0 pada level yang mereka tuntut.

Setiap output dipotong pada α-nya (clipping, metode Mamdani). Hasil potongan digabung dengan operator MAX. Sangat Baik terpotong di 0,75, dan Baik di 0,25.

**Langkah 3: Defuzzifikasi (centroid)**
Skor = Σ(x · μ(x)) / Σ μ(x), untuk x dari 0 sampai 100.

**Hasil: skor kinerja = 82,56.** Dengan kategori yang kami tetapkan (Kurang < 50, Cukup < 70, Baik < 85, Sangat Baik ≥ 85), skor ini masuk kategori **Baik**.

## 5. Verifikasi dan catatan penting
- Perhitungan di atas sama dengan keluaran `python3 fuzzy_spk_kinerja.py`.
- **Perbedaan dengan slide:** Materi menyebut skor **81** dengan kategori **Sangat Baik**. Kami tidak bisa mereproduksi angka itu dari aturan dan input di slide, karena hasil fuzzy sangat bergantung pada bentuk dan batas fungsi keanggotaan yang tidak dijelaskan di materi. Dengan fungsi yang kami tetapkan, hasilnya 82,56 (Baik). Laporan ini melaporkan hasil kami sendiri. Bila dosen punya parameter asli, masukkan ke skrip dan bandingkan.
- **Koreksi versi sebelumnya:** Pada versi awal skrip, fungsi trapesium membuat nilai keanggotaan di ujung semesta menjadi 0 (bukan 1), dan basis aturan hanya 6 aturan sehingga ada kombinasi tanpa aturan aktif. Keduanya sudah diperbaiki, dan angka di laporan ini adalah hasil versi yang sudah diperbaiki.

## 6. Kesimpulan dan keterbatasan
- Sistem memberi skor yang bisa ditelusuri: setiap skor bisa dilacak ke aturan yang aktif dan nilai α-nya.
- Hasil sangat dipengaruhi batas fungsi keanggotaan. Perubahan kecil pada batas bisa menggeser skor, sehingga batas perlu divalidasi dengan pakar atau data historis.
- Pengujian dilakukan pada satu kasus input. Langkah berikutnya: uji dengan 10–20 kasus dan bandingkan hasilnya dengan penilaian manajer.
- Sistem ini alat bantu, bukan keputusan akhir. Keputusan promosi atau sanksi tetap oleh manusia (human-in-the-loop, sesuai TP2).

## 7. Referensi
1. Zadeh, L. A. (1965). Fuzzy sets. *Information and Control*, 8(3), 338–353.
2. Mamdani, E. H., & Assilian, S. (1975). An experiment in linguistic synthesis with a fuzzy logic controller. *International Journal of Man-Machine Studies*, 7(1), 1–13.
3. Klir, G. J., & Yuan, B. (1995). *Fuzzy Sets and Fuzzy Logic: Theory and Applications*. Prentice Hall.

**Catatan:** Sitasi di atas perlu dicocokkan di Google Scholar sebelum dikumpulkan.
