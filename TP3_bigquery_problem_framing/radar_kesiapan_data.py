"""
TP3 — Penilaian Kesiapan Data 5C+1 (skor 0–5 per dimensi) dan radar chart.
Ambang: total < 18 (dari maksimum 30) = data belum siap, kembali ke data engineering.
Pemakaian: ubah dict SKOR lalu jalankan: python3 radar_kesiapan_data.py
"""
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

SKOR = {  # ISI dengan penilaian kelompok, beri alasan singkat di laporan
    "Complete\n(kelengkapan)":   2,
    "Consistent\n(konsistensi)": 3,
    "Correct\n(kebenaran)":      5,
    "Current\n(kesegaran)":      4,
    "Compliant\n(UU PDP)":       4,
    "Contextual\n(konteks)":     1,
}
AMBANG = 18
total = sum(SKOR.values())
print(f"Total skor: {total} / 30")
print("Status:", "SIAP untuk modeling" if total >= AMBANG else "BELUM SIAP — buat rekomendasi perbaikan")

labels = list(SKOR.keys()); vals = list(SKOR.values())
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
angles += angles[:1]; vals_p = vals + vals[:1]
fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
ax.plot(angles, vals_p, "o-", linewidth=2); ax.fill(angles, vals_p, alpha=0.25)
ax.set_xticks(angles[:-1]); ax.set_xticklabels(labels, fontsize=8)
ax.set_ylim(0, 5); ax.set_title(f"Kesiapan Data 5C+1 — total {total}/30")
plt.tight_layout(); plt.savefig("radar_kesiapan_data.png", dpi=130)
print("Tersimpan: radar_kesiapan_data.png")
