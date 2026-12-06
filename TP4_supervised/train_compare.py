"""
TP4 - Bandingkan KNN, Naive Bayes, Decision Tree, dan SVM dengan 5-fold cross-validation.
Pemakaian:
    python3 train_compare.py data_akademik_anonim.csv --target status
Keluaran:
    hasil_perbandingan.csv, model_terbaik.joblib, meta_fitur.json, confusion_matrix.png
"""
import argparse, json
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.model_selection import StratifiedKFold, cross_validate, GridSearchCV, train_test_split
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, accuracy_score, f1_score

ap = argparse.ArgumentParser()
ap.add_argument("csv"); ap.add_argument("--target", required=True)
ap.add_argument("--drop", nargs="*", default=[], help="kolom ID/identitas yang dibuang (mis. NIM)")
args = ap.parse_args()

df = pd.read_csv(args.csv).drop(columns=args.drop, errors="ignore").dropna(subset=[args.target])
y = df[args.target].astype(str)
X = df.drop(columns=[args.target])
num_cols = X.select_dtypes(include=np.number).columns.tolist()
cat_cols = [c for c in X.columns if c not in num_cols]

def prep(scale=True):
    num = [("imp", SimpleImputer(strategy="median"))] + ([('sc', StandardScaler())] if scale else [])
    cat = [("imp", SimpleImputer(strategy="most_frequent")), ("oh", OneHotEncoder(handle_unknown="ignore"))]
    return ColumnTransformer([("num", Pipeline(num), num_cols), ("cat", Pipeline(cat), cat_cols)])

models = {
    "KNN": Pipeline([("prep", prep(True)), ("clf", KNeighborsClassifier(n_neighbors=5))]),
    "NaiveBayes": Pipeline([("prep", prep(False)), ("clf", GaussianNB())]),
    "DecisionTree": Pipeline([("prep", prep(False)), ("clf", DecisionTreeClassifier(max_depth=5, random_state=42))]),
    "SVM_RBF": Pipeline([("prep", prep(True)), ("clf", SVC(kernel="rbf", C=1.0, gamma="scale", probability=True))]),
}

grids = {
    "KNN": {"clf__n_neighbors": [3, 5, 7, 9, 11]},
    "DecisionTree": {"clf__max_depth": [3, 5, 7, None], "clf__min_samples_leaf": [1, 5, 10]},
    "SVM_RBF": {"clf__C": [0.1, 1, 10], "clf__gamma": ["scale", 0.01, 0.1]},
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = ["accuracy", "precision_macro", "recall_macro", "f1_macro"]
rows = []
for name, pipe in models.items():
    est = GridSearchCV(pipe, grids[name], cv=3, scoring="f1_macro", n_jobs=-1) if name in grids else pipe
    res = cross_validate(est, X, y, cv=cv, scoring=scoring, n_jobs=-1)
    row = {"model": name}
    for m in scoring:
        v = res[f"test_{m}"]; row[m] = f"{v.mean():.3f} ± {v.std():.3f}"; row[m + "_mean"] = v.mean()
    rows.append(row)
    print(f"{name:14s} F1-macro = {row['f1_macro']}")

hasil = pd.DataFrame(rows).sort_values("f1_macro_mean", ascending=False)
hasil.to_csv("hasil_perbandingan.csv", index=False)
print("\n", hasil[["model"] + scoring].to_string(index=False))

best_name = hasil.iloc[0]["model"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
best = models[best_name]
if best_name in grids:
    best = GridSearchCV(best, grids[best_name], cv=3, scoring="f1_macro", n_jobs=-1).fit(Xtr, ytr).best_estimator_
else:
    best = best.fit(Xtr, ytr)
pred = best.predict(Xte)

holdout = {
    "model": best_name,
    "accuracy": accuracy_score(yte, pred),
    "f1_macro": f1_score(yte, pred, average="macro", zero_division=0),
    "classification_report": classification_report(yte, pred, zero_division=0, output_dict=True),
}
json.dump(holdout, open("holdout_metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"\nModel terbaik: {best_name} — evaluasi hold-out 20%:")
print(classification_report(yte, pred, zero_division=0))

ConfusionMatrixDisplay.from_predictions(yte, pred, cmap="Blues")
plt.title(f"Confusion Matrix — {best_name}"); plt.tight_layout(); plt.savefig("confusion_matrix.png", dpi=120)

best.fit(X, y)
joblib.dump(best, "model_terbaik.joblib")
meta = {"target": args.target, "num_cols": num_cols, "cat_cols": cat_cols, "model": best_name,
        "options": {c: sorted(X[c].dropna().astype(str).unique().tolist()) for c in cat_cols},
        "ranges": {c: [float(X[c].min()), float(X[c].max())] for c in num_cols}}
json.dump(meta, open("meta_fitur.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("\nTersimpan: model_terbaik.joblib, meta_fitur.json, hasil_perbandingan.csv, confusion_matrix.png, holdout_metrics.json")
