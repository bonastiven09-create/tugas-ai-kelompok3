"""
Aplikasi Streamlit sederhana untuk memprediksi status mahasiswa dengan model terbaik.
Jalankan:  streamlit run app_streamlit.py
Syarat: model_terbaik.joblib dan meta_fitur.json dihasilkan oleh train_compare.py
"""
import json
import joblib, pandas as pd, streamlit as st

st.set_page_config(page_title="Prediksi Status Mahasiswa", page_icon="🎓")
st.title("🎓 Prediksi Status Mahasiswa")
st.caption("Alat bantu wali dosen. Hasil prediksi adalah peringatan awal, bukan keputusan akhir. Keputusan tetap oleh manusia.")

@st.cache_resource
def load():
    return joblib.load("model_terbaik.joblib"), json.load(open("meta_fitur.json", encoding="utf-8"))

model, meta = load()
st.info(f"Model yang dipakai: **{meta['model']}**")

inputs = {}
with st.form("form"):
    for c in meta["num_cols"]:
        lo, hi = meta["ranges"][c]
        inputs[c] = st.number_input(c, value=float(lo), min_value=float(lo), max_value=float(hi) if hi > lo else None)
    for c in meta["cat_cols"]:
        inputs[c] = st.selectbox(c, meta["options"][c])
    submit = st.form_submit_button("Prediksi")

if submit:
    row = pd.DataFrame([inputs])
    pred = model.predict(row)[0]
    st.success(f"Prediksi {meta['target']}: **{pred}**")
    if hasattr(model, "predict_proba"):
        proba = pd.Series(model.predict_proba(row)[0], index=model.classes_).sort_values(ascending=False)
        st.bar_chart(proba)
