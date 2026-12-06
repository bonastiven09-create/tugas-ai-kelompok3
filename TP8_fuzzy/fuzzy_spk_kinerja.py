"""
TP8 - Fuzzy Logic (Mamdani) untuk SPK Penilaian Kinerja.
Contoh kasus dari materi Prof. PoSi: 3 input, 1 output.
Input  : Kedisiplinan, Kualitas Kerja, Kerja Sama (skala 0-100)
Output : Skor Kinerja (skala 0-100), defuzzifikasi centroid.

Cara pakai: python3 fuzzy_spk_kinerja.py
Untuk kasus kelompok sendiri: ubah bagian MEMBERSHIP dan RULES.
"""
import itertools
import numpy as np

# ---------- Fungsi keanggotaan ----------
def trimf(x, a, b, c):
    x = np.asarray(x, dtype=float)
    return np.maximum(np.minimum((x - a) / (b - a + 1e-12), (c - x) / (c - b + 1e-12)), 0)

def trapmf(x, a, b, c, d):
    # Bahu kiri (a == b) dan bahu kanan (c == d) bernilai 1 di dalam bahu, bukan 0
    x = np.asarray(x, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        left = np.where(b > a, (x - a) / (b - a), np.where(x >= a, 1.0, 0.0))
        right = np.where(d > c, (d - x) / (d - c), np.where(x <= d, 1.0, 0.0))
    return np.clip(np.minimum(np.minimum(left, right), 1.0), 0.0, 1.0)

X = np.arange(0, 101, 1.0)  # semesta pembicaraan output

MEMBERSHIP = {
    "Disiplin": {
        "Rendah": lambda v: trapmf(v, 0, 0, 30, 50),
        "Sedang": lambda v: trimf(v, 40, 60, 80),
        "Tinggi": lambda v: trapmf(v, 60, 80, 100, 100),
    },
    "Kualitas": {
        "Rendah": lambda v: trapmf(v, 0, 0, 30, 50),
        "Sedang": lambda v: trimf(v, 40, 60, 80),
        "Tinggi": lambda v: trapmf(v, 60, 80, 100, 100),
    },
    "KerjaSama": {
        "Rendah": lambda v: trapmf(v, 0, 0, 30, 50),
        "Sedang": lambda v: trimf(v, 40, 60, 80),
        "Tinggi": lambda v: trapmf(v, 60, 80, 100, 100),
    },
}

OUTPUT_SETS = {
    "Kurang":      trapmf(X, 0, 0, 30, 50),
    "Cukup":       trimf(X, 30, 50, 70),
    "Baik":        trimf(X, 50, 70, 90),
    "Sangat Baik": trapmf(X, 70, 85, 100, 100),
}

# ---------- Basis aturan (IF-THEN) ----------
# Basis aturan LENGKAP: 3 x 3 x 3 = 27 aturan, satu untuk setiap kombinasi level input.
# Output ditentukan dari total poin: Tinggi=2, Sedang=1, Rendah=0 (total 0..6)
#   6       -> Sangat Baik
#   4..5    -> Baik
#   2..3    -> Cukup
#   0..1    -> Kurang
# Setiap aturan berbentuk IF <var1> AND <var2> AND <var3> THEN <output>.
POIN = {"Tinggi": 2, "Sedang": 1, "Rendah": 0}
def _output_dari_poin(p):
    if p == 6: return "Sangat Baik"
    if p >= 4: return "Baik"
    if p >= 2: return "Cukup"
    return "Kurang"

RULES = []
for d, k, s_ in itertools.product(["Rendah", "Sedang", "Tinggi"], repeat=3):
    total = POIN[d] + POIN[k] + POIN[s_]
    RULES.append(([("Disiplin", d), ("Kualitas", k), ("KerjaSama", s_)], "AND", _output_dari_poin(total)))

def fuzzify(inputs):
    return {var: {lab: float(f(inputs[var])) for lab, f in sets.items()}
            for var, sets in MEMBERSHIP.items()}

def infer(inputs, verbose=True):
    mu = fuzzify(inputs)
    if verbose:
        print("== 1. Fuzzifikasi ==")
        for var, labs in mu.items():
            print(f"  {var} = {inputs[var]}: " +
                  ", ".join(f"{k}={v:.2f}" for k, v in labs.items()))
    aggregated = np.zeros_like(X)
    if verbose:
        print("\n== 2. Inferensi (aktivasi aturan) ==")
    for i, (conds, op, out) in enumerate(RULES, 1):
        degrees = [mu[v][lab] for v, lab in conds]
        strength = min(degrees) if op == "AND" else max(degrees)
        if verbose and strength > 0:
            cond_txt = f" {op} ".join(f"{v} {lab}" for v, lab in conds)
            print(f"  R{i}: IF {cond_txt} THEN {out}  -> alpha = {strength:.2f}")
        clipped = np.minimum(strength, OUTPUT_SETS[out])   # Mamdani: potong (clip)
        aggregated = np.maximum(aggregated, clipped)        # agregasi: MAX
    return aggregated

def centroid(aggregated):
    if aggregated.sum() == 0:
        return float("nan")
    return float((X * aggregated).sum() / aggregated.sum())   # defuzzifikasi centroid

def label_skor(s):
    if s < 50: return "Kurang"
    if s < 70: return "Cukup"
    if s < 85: return "Baik"
    return "Sangat Baik"

if __name__ == "__main__":
    contoh = {"Disiplin": 80, "Kualitas": 75, "KerjaSama": 85}
    print("Input:", contoh, "\n")
    agg = infer(contoh)
    skor = centroid(agg)
    print(f"\n== 3. Defuzzifikasi (centroid) ==")
    print(f"  Skor crisp = {skor:.2f}  -> kategori: {label_skor(skor)}")
