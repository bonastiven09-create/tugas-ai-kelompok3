# Panduan Labeling dan Etika — Tugas Analisis Sentimen (TP7)

## Prinsip etika (wajib)
1. **Jangan kumpulkan data pribadi.** Hapus nama akun, foto profil, nomor telepon, dan tautan profil sebelum menyimpan. Gunakan kolom `id` acak.
2. **Jangan kumpulkan atau menyebarkan ujaran kebencian, hoaks, atau konten yang menyerang individu.** Bila menemukan komentar seperti ini, jangan masukkan ke dataset.
3. **Patuhi aturan platform** tempat data diambil (ketentuan layanan media sosial dan hak cipta berita). Lebih aman memakai kolom komentar berita yang terbuka, atau data survei yang kelompok kumpulkan sendiri dengan persetujuan responden.
4. **Netral.** Tugas ini mengukur opini yang ada di data. Tidak ada tujuan mendukung atau menjatuhkan calon mana pun. Laporan harus menyajikan hasil apa adanya.
5. **Laporkan keterbatasan.** Jika jumlah komentar untuk satu calon jauh lebih banyak, atau sumbernya hanya satu platform, nyatakan itu sebagai batasan.

## Kriteria label (diterapkan secara konsisten)
Label menilai **sentimen komentar terhadap calon yang dibahas**, bukan apakah pembaca setuju dengan politik komentar itu.

| Label | Ciri | Contoh |
|---|---|---|
| positif | Ungkapan penilaian baik atau dukungan terhadap calon, kinerja, atau gagasannya | "Gagasannya jelas dan masuk akal." |
| negatif | Ungkapan penilaian buruk, kritik, atau kekecewaan | "Janjinya belum ada buktinya." |
| netral | Fakta, pertanyaan, atau informasi tanpa penilaian | "Debat dilaksanakan hari Selasa." |

**Kasus sulit:**
- *Sarkasme:* "Hebat sekali, sudah janji sepuluh kali" → negatif. Tandai di kolom catatan.
- *Negasi:* "Tidak mengecewakan" → positif. Jangan baca "tidak" sebagai pembalik sembarangan. Pastikan maknanya dinilai utuh.
- *Komentar campuran:* pilih sentimen dominan. Bila benar-benar seimbang, beri label netral dan catat.
- *Komentar yang tidak jelas merujuk ke calon:* beri label netral, atau buang bila tidak bisa dipastikan.

## Prosedur
1. Dua anggota melabeli secara terpisah pada 30 komentar pertama. Hitung kesepakatan (persentase sama, idealnya ≥ 80%).
2. Bila kesepakatan rendah, diskusikan perbedaan dan perbarui panduan ini.
3. Anggota ketiga melabeli sisanya, dan kasus yang ragu dibahas bersama.
4. Simpan catatan labeling di kolom `catatan` untuk kasus sulit.

## Format file
`id, kandidat, komentar, label` (plus kolom `catatan` bila perlu, tidak dimasukkan ke pipeline). Tidak ada kolom identitas pengguna.
