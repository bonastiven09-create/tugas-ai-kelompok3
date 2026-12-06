"""
TP5 - Latihan Unsupervised Learning: K-Means, Elbow, Silhouette,
Hierarchical (dendrogram), dan PCA.
Pemakaian: python3 latihan_TP5.py data_pelanggan_contoh.csv
"""
import sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.decomposition import PCA

path = sys.argv[1] if len(sys.argv) > 1 else "data_pelanggan_contoh.csv"
df = pd.read_csv(path)
fitur = [c for c in df.columns if c != "id_pelanggan"]
X_raw = df[fitur].values
X = StandardScaler().fit_transform(X_raw)           # wajib: standardisasi sebelum jarak

# ---- 1. K-Means, K=3 ----
km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(X)
df["klaster_kmeans"] = km.labels_
print("== 1. K-Means K=3 ==")
print("Jumlah anggota per klaster:\n", df["klaster_kmeans"].value_counts().sort_index().to_string(), "\n")
profil = df.groupby("klaster_kmeans")[fitur].mean().round(2)
print("Rata-rata tiap fitur per klaster (satuan asli):\n", profil.to_string(), "\n")
print(f"Silhouette score K=3: {silhouette_score(X, km.labels_):.3f}\n")

# ---- 2. Elbow + silhouette untuk memilih K ----
print("== 2. Elbow & Silhouette ==")
for k in range(2, 7):
    m = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    print(f"K={k}: inertia={m.inertia_:.2f}  silhouette={silhouette_score(X, m.labels_):.3f}")
inertias = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_ for k in range(1, 7)]
plt.figure(figsize=(5, 3.5)); plt.plot(range(1, 7), inertias, "o-")
plt.xlabel("K"); plt.ylabel("Inertia"); plt.title("Elbow Method"); plt.tight_layout()
plt.savefig("elbow.png", dpi=120); plt.close()

# ---- 3. Hierarchical (Ward) + dendrogram ----
Z = linkage(X, method="ward")
plt.figure(figsize=(8, 4))
dendrogram(Z, labels=df["id_pelanggan"].tolist(), leaf_rotation=90)
plt.axhline(y=Z[-3, 2] + 1e-6, color="r", linestyle="--")   # potong untuk 3 klaster
plt.title("Dendrogram (Ward) - garis merah = potong K=3"); plt.tight_layout()
plt.savefig("dendrogram.png", dpi=120); plt.close()
df["klaster_hier"] = fcluster(Z, t=3, criterion="maxclust")
print("\n== 3. Hierarchical K=3 ==")
print("Kesesuaian dengan K-Means (Adjusted Rand Index):",
      round(adjusted_rand_score(df["klaster_kmeans"], df["klaster_hier"]), 3))

# ---- 4. PCA ----
pca = PCA().fit(X)
kum = np.cumsum(pca.explained_variance_ratio_)
print("\n== 4. PCA ==")
for i, (r, c) in enumerate(zip(pca.explained_variance_ratio_, kum), 1):
    print(f"PC{i}: explained variance={r*100:.1f}%  kumulatif={c*100:.1f}%")
n_keep = int(np.argmax(kum >= 0.90) + 1)
print(f"Komponen yang dipertahankan (>=90% variansi): {n_keep}")

df.to_csv("hasil_klaster.csv", index=False)
print("\nFile tersimpan: hasil_klaster.csv, elbow.png, dendrogram.png")
