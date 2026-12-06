"""
TP2 - Audit fairness model publik dengan Fairlearn.
Dataset default: UCI Adult (Income >50K), diambil via OpenML (butuh internet).
Atribut sensitif default: 'sex'.

Pemakaian:
    python3 audit_fairness.py                       # pakai Adult dari OpenML
    python3 audit_fairness.py --csv data.csv --target y --sensitive gender

Metrik:
  - Demographic Parity Difference (selisih selection rate antar grup; 0 = adil)
  - Demographic Parity Ratio (min/max selection rate; <0,8 = indikasi bias, aturan four-fifths)
  - Equalized Odds Difference (selisih TPR dan FPR antar grup; 0 = adil)
"""
import argparse
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score
from fairlearn.metrics import (MetricFrame, demographic_parity_difference,
                               demographic_parity_ratio, equalized_odds_difference,
                               selection_rate, true_positive_rate, false_positive_rate)

ap = argparse.ArgumentParser()
ap.add_argument("--csv"); ap.add_argument("--target", default="income")
ap.add_argument("--sensitive", default="sex")
args = ap.parse_args()

if args.csv:
    df = pd.read_csv(args.csv)
    y = df.pop(args.target)
else:
    from sklearn.datasets import fetch_openml
    data = fetch_openml("adult", version=2, as_frame=True)
    df, y = data.data, (data.target == ">50K").astype(int)
    df = df.drop(columns=["education"], errors="ignore")  # hindari duplikasi dengan education-num

# Pastikan label biner 0/1
if y.dtype == object or str(y.dtype) == "str":
    y = (y.astype(str).str.contains(">50K|1|yes|Yes")).astype(int)

A = df[args.sensitive].astype(str)
num = df.select_dtypes(include=np.number).columns.tolist()
cat = [c for c in df.columns if c not in num]
X = df.drop(columns=[args.sensitive]) if args.sensitive in num + cat else df
num = [c for c in num if c != args.sensitive]; cat = [c for c in cat if c != args.sensitive]

pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat),
])
model = Pipeline([("prep", pre), ("clf", LogisticRegression(max_iter=2000))])

X_tr, X_te, y_tr, y_te, A_tr, A_te = train_test_split(
    X, y, A, test_size=0.3, stratify=y, random_state=42)
model.fit(X_tr, y_tr)
pred = model.predict(X_te)
score = model.predict_proba(X_te)[:, 1]

print(f"Ukuran data uji: {len(y_te)} | Akurasi: {accuracy_score(y_te, pred):.3f} | AUC: {roc_auc_score(y_te, score):.3f}\n")

mf = MetricFrame(metrics={"selection_rate": selection_rate, "TPR": true_positive_rate,
                          "FPR": false_positive_rate, "jumlah": lambda yt, yp: len(yt)},
                 y_true=y_te, y_pred=pred, sensitive_features=A_te)
print("== Metrik per grup (", args.sensitive, ") ==")
print(mf.by_group.round(3).to_string(), "\n")

print("== Ringkasan fairness ==")
dp_diff = demographic_parity_difference(y_te, pred, sensitive_features=A_te)
dp_ratio = demographic_parity_ratio(y_te, pred, sensitive_features=A_te)
eo_diff = equalized_odds_difference(y_te, pred, sensitive_features=A_te)
print(f"Demographic Parity Difference : {dp_diff:.3f}   (ideal 0)")
print(f"Demographic Parity Ratio      : {dp_ratio:.3f}   (ideal 1; <0,80 = indikasi bias menurut aturan four-fifths)")
print(f"Equalized Odds Difference     : {eo_diff:.3f}   (ideal 0)")
print("\nCatatan: angka ini valid untuk model dan split ini saja. Ulangi dengan beberapa seed bila ingin melaporkan ketidakpastian.")
