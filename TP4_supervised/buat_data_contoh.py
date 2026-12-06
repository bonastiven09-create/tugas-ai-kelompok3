"""Membuat dataset akademik SIMULASI untuk menguji alur TP4.
Hasil dari data ini BUKAN hasil pada mahasiswa nyata dan tidak boleh dilaporkan sebagai data kelompok.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600

ips = np.clip(rng.normal(3.15, 0.48, n), 1.0, 4.0)
kehadiran = np.clip(rng.normal(86, 9, n), 20, 100)
sks = rng.integers(90, 145, n)
gangguan = np.clip(rng.integers(0, 12, n), 0, 10)
semester = rng.integers(2, 9, n)
program_studi = rng.choice(["Sistem Informasi", "Teknik Informatika", "Manajemen Informatika"], n,
                           p=[0.55, 0.25, 0.20])

skor = (ips - 2.0) * 1.4 + (kehadiran - 70) / 20 - gangguan * 0.10 + rng.normal(0, 0.45, n)
status = np.where(skor > 1.75, "Aktif", np.where(skor > 0.65, "Cuti", "DO"))

# Bersihkan bentuk agar meniru kelas yang tidak seimbang.
status = np.where((ips < 1.9) | ((kehadiran < 55) & (gangguan > 7)), "DO", status)
status = np.where((ips >= 3.25) & (kehadiran >= 90) & (gangguan == 0), "Aktif", status)

# Persentase DO sengaja dijaga sekitar 15–20 persen.
df = pd.DataFrame({
    "NIM": [f"TEST-{i:05d}" for i in range(1, n + 1)],
    "IPS": ips,
    "Kehadiran_Persen": kehadiran,
    "SKS_Diambil": sks,
    "Semester": semester,
    "Jumlah_Keikutsertaan": gangguan,
    "Program_Studi": program_studi,
    "Status": status,
})

# Tambahkan missing value kecil yang aman dan tidak mengubah struktur kelas.
for col, frac in [("IPS", 0.03), ("Kehadiran_Persen", 0.02), ("Jumlah_Keikutsertaan", 0.02)]:
    mask = rng.random(n) < frac
    df.loc[mask, col] = np.nan

df.to_csv("data_akademik_simulasi.csv", index=False)
print(f"Tersimpan: data_akademik_simulasi.csv ({len(df)} baris)")
print(df["Status"].value_counts().to_string())
