"""Membuat data SIMULASI 20 pelanggan untuk latihan.
CATATAN: ini data buatan, bukan data nyata. Ganti dengan data kelompok bila tersedia."""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
rows = []
# 3 pola perilaku yang disimulasikan
for i in range(7):   # hemat: sering beli kecil saat diskon
    rows.append([rng.normal(1.5, .4), rng.normal(120, 25), rng.normal(6, 2)])
for i in range(7):   # setia: beli rutin, nilai sedang
    rows.append([rng.normal(4.5, .5), rng.normal(250, 30), rng.normal(24, 4)])
for i in range(6):   # premium: jarang beli, nilai besar
    rows.append([rng.normal(1.0, .3), rng.normal(900, 80), rng.normal(18, 5)])
df = pd.DataFrame(rows, columns=["frekuensi_beli_per_bulan", "rata_rata_belanja_ribu", "lama_jadi_pelanggan_bulan"])
df[["frekuensi_beli_per_bulan", "rata_rata_belanja_ribu", "lama_jadi_pelanggan_bulan"]] = df.round(2)
df.insert(0, "id_pelanggan", [f"P{i:02d}" for i in range(1, 21)])
df.to_csv("data_pelanggan_contoh.csv", index=False)
print(df.to_string(index=False))
