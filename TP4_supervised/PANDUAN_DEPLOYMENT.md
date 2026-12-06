# Panduan Deployment TP4 — Streamlit

## Yang sudah siap

- `app_streamlit.py`
- `model_terbaik.joblib`
- `meta_fitur.json`
- `requirements.txt` di root proyek

## Opsi paling mudah: Streamlit Community Cloud

1. Buka repository GitHub kelompok.
2. Pastikan folder TP4 dan file model sudah ikut commit/push.
3. Buka https://share.streamlit.io.
4. Login menggunakan akun GitHub.
5. Pilih repository, branch, dan main file:
   `TP4_supervised/app_streamlit.py`.
6. Tekan **Deploy**.

## Jalankan lokal

```bash
cd TP4_supervised
python -m streamlit run app_streamlit.py
```

## Catatan penting

- Model saat ini dilatih pada `data_akademik_simulasi.csv`, bukan data mahasiswa nyata.
- Jangan menyebut link lokal atau cloud sebagai bukti performa pada mahasiswa FST UNPRI.
- Sebelum produksi, ganti data simulasi dengan data akademik anonim yang sah, jalankan ulang pelatihan, dan lakukan audit drift serta fairness.
- Jangan upload NIM, nama, alamat, nomor telepon, atau identitas lain ke repository GitHub.
