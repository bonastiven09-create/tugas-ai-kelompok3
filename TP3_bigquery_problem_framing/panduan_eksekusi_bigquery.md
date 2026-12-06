# Panduan Eksekusi Hasil BigQuery TP3

## 1. Prasyarat

1. Masuk ke akun Google yang memiliki akses ke BigQuery Console.
2. Pilih atau buat project untuk billing/dry run.
3. Pastikan project memiliki billing atau kuota BigQuery yang aktif.

## 2. Jalankan query

1. Buka `eda_thelook_orders.sql`.
2. Jalankan `Dry Run` terlebih dahulu untuk memeriksa biaya tanpa mengambil data.
3. Jalankan Q1 sampai Q9 satu per satu.
4. Simpan output sebagai CSV atau screenshot dengan nama query dan tanggal eksekusi.

## 3. Isi laporan

Untuk Q1–Q5, catat:

- Query yang dijalankan.
- Jumlah baris dan pembilang/penyebut.
- Hasil persentase.
- Satu implikasi tindakan yang dapat dilakukan.

Untuk Q6–Q9, catat:

- Jumlah timestamp janggal dan persentasenya.
- Jumlah duplikat dan persentasenya.
- Nilai `num_of_item` yang negatif/nol/null.
- Status yang asing atau tidak sesuai kamus.

## 4. Menilai 5C+1

Isi skor berdasarkan bukti, bukan perkiraan:

| Skor | Arti umum |
|---:|---|
| 0 | Tidak ada bukti atau data tidak dapat digunakan |
| 1 | Besar masalah; kualitas jauh di bawah kebutuhan |
| 2 | Masalah signifikan dan perlu perbaikan besar |
| 3 | Cukup; beberapa masalah dapat ditoleransi |
| 4 | Baik; masalah kecil dan dapat dikendalikan |
| 5 | Sangat baik; bukti lengkap dan konsisten |

Setelah skor final tersedia, ubah dictionary `SKOR` pada `radar_kesiapan_data.py`, jalankan skrip, dan lampirkan `radar_kesiapan_data.png`.

## 5. Kebenaran laporannya

Jangan mengisi angka pada laporan dari perkiraan. Catat:

- Nama project BigQuery.
- Tanggal eksekusi.
- Versi atau tanggal pembaruan tabel publik.
- Jumlah baris yang diperoleh.
- Bukti CSV atau screenshot.
