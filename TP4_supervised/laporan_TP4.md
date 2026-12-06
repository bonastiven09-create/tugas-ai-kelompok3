# TP4 — Machine Learning Supervised: KNN, Naive Bayes, Decision Tree, SVM
**Kelompok 3:** Jesslin Felixa Pasaribu (253303621224), Bona Stiven Hutagalung (253303621216), Herdianta Yuventus Tarigan (253303621206)
**Mata kuliah:** Kecerdasan Buatan / Machine Learning — S1 Sistem Informasi, FST UNPRI

> **Status data:** Laporan ini memuat hasil pengujian pada `data_akademik_simulasi.csv`, bukan hasil dari mahasiswa atau data akademik FST UNPRI. Dataset simulasi dibuat untuk membuktikan bahwa pipeline, perbandingan model, penyimpanan model, dan aplikasi Streamlit dapat dijalankan. Dataset ini tidak boleh disajikan sebagai bukti performa pada data nyata.

## 1. Pendahuluan dan masalah SI

Masalah yang diangkat adalah mendeteksi mahasiswa berisiko berdasarkan fitur akademik sederhana, lalu mengklasifikasikan status menjadi **Aktif**, **Cuti**, atau **DO**. Pada konteks nyata, hasil dapat dipakai sebagai peringatan dini oleh wali dosen agar mahasiswa mendapat pendampingan sebelum keputusan akademik final.

Target klasifikasi adalah kolom `Status`. Model hanya alat bantu, bukan keputusan otomatis. Keputusan tetap berada pada manusia dan harus mempertimbangkan konteks individu, bukti lain, serta kemungkinan banding.

## 2. Dataset dan pra-pemrosesan

### Sumber dan status dataset

* **Dataset pengujian:** `data_akademik_simulasi.csv`, 600 baris dan 8 kolom.
* **Dataset nyata:** belum tersedia. Karena itu hasil di laporan ini tidak dapat digunakan untuk kesimpulan performa mahasiswa FST UNPRI.
* Kolom identitas `NIM` dibuang sebelum pelatihan menggunakan opsi `--drop NIM`.
* Kolom target adalah `Status`; baris dengan target kosong dibuang.

**Komposisi simulasi:** 327 Aktif (54,5%), 212 Cuti (35,3%), dan 61 DO (10,2%). Distribusi ini menunjukkan ketidakseimbangan kelas meskipun tidak ekstrem.

### Fitur

Fitur numerik: `IPS`, `Kehadiran_Persen`, `SKS_Diambil`, `Semester`, dan `Jumlah_Keikutsertaan`. Fitur kategorikal: `Program_Studi`.

### Prapemrosesan

* Missing value numerik diimputasi median; missing value kategorikal diimputasi modus.
* `StandardScaler` diterapkan untuk KNN dan SVM.
* `OneHotEncoder` diterapkan pada `Program_Studi`.
* Naive Bayes dan Decision Tree tidak menggunakan scaling numerik.
* Pembagian: 80% latih/validasi dan hold-out 20% untuk evaluasi akhir.
* Perbandingan CV: 5-fold stratified dengan `random_state=42`.
* Tuning parameter dilakukan pada data latih di dalam 3-fold GridSearch, sehingga fold uji tidak dipakai memilih parameter.

## 3. Model dan parameter tuning

| Model | Parameter yang dituning |
|---|---|
| KNN | k ∈ {3, 5, 7, 9, 11} |
| Naive Bayes (Gaussian) | Tidak ada parameter utama |
| Decision Tree | max_depth ∈ {3, 5, 7, None}; min_samples_leaf ∈ {1, 5, 10} |
| SVM (RBF) | C ∈ {0.1, 1, 10}; gamma ∈ {scale, 0.01, 0.1} |

## 4. Hasil perbandingan pada dataset simulasi

Hasil 5-fold stratified cross-validation:

| Model | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) |
|---|---:|---:|---:|---:|
| SVM (RBF) | 0,707 ± 0,016 | 0,672 ± 0,063 | 0,605 ± 0,033 | 0,624 ± 0,040 |
| Naive Bayes | 0,717 ± 0,024 | 0,708 ± 0,078 | 0,601 ± 0,028 | 0,624 ± 0,034 |
| Decision Tree | 0,662 ± 0,037 | 0,603 ± 0,060 | 0,578 ± 0,049 | 0,586 ± 0,055 |
| KNN | 0,672 ± 0,025 | 0,618 ± 0,076 | 0,533 ± 0,035 | 0,548 ± 0,045 |

SVM dipilih sebagai model terbaik berdasarkan urutan F1-macro pada 5-fold CV dan digunakan pada hold-out.

### Evaluasi hold-out 20%

* Accuracy: **0,742**
* F1-macro: **0,717**
* SVM menguji 120 baris simulasi.
* Kelas Aktif: precision 0,786, recall 0,846, F1 0,815.
* Kelas Cuti: precision 0,643, recall 0,628, F1 0,635.
* Kelas DO: precision 0,875, recall 0,583, F1 0,700.

**Mengapa F1-macro dipakai?** Accuracy dapat tampak tinggi meskipun model salah mengenali kelas minoritas. F1-macro memberi bobot yang sama pada setiap kelas. Pada dataset nyata, metrik harus dilihat bersama distribusi kelas aktual dan biaya kesalahan.

### Confusion matrix

Confusion matrix model SVM terdapat pada `confusion_matrix.png`. Pada data simulasi, kesalahan yang menonjol adalah prediksi mahasiswa Cuti sebagai Aktif/Cuti dan perbedaan recall antara kelas. Secara khusus, recall DO pada hold-out adalah 58,3%, artinya sekitar 41,7% mahasiswa DO pada sampel simulasi tidak terdeteksi oleh model.

**Lebih berbahaya mana, false positive atau false negative?** Untuk peringatan dini, **false negative umumnya lebih berbahaya** karena mahasiswa berisiko tidak mendapat dukungan. Namun false positive tetap bermasalah karena dapat menimbulkan stigma, kecemasan, atau beban wawancara. Jadi model seharusnya memakai ambang peringatan, review manusia, dan jalur banding.

## 5. Model terbaik dan interpretasi

* **Model terbaik pada pengujian simulasi:** SVM (RBF).
* **Hold-out:** accuracy 0,742 dan F1-macro 0,717.
* **Interpretasi:** SVM dengan fitur berskala tidak mudah dijelaskan oleh satu aturan IF-THEN sederhana. Untuk konteks mahasiswa, interpretasi operasional dapat menggunakan analisis permukaan keputusan, koefisien perubahan, atau SHAP/PDP pada data nyata. Decision Tree lebih mudah dijelaskan, tetapi pada simulasi ini menghasilkan F1-macro lebih rendah.
* **Trade-off:** SVM cenderung lebih kuat tetapi kurang transparan bagi pimpinan. Decision Tree lebih mudah dijelaskan tetapi risiko overfitting lebih besar pada parameter yang tidak stabil. Untuk proses yang berdampak pada manusia, interpretabilitas dan mekanisme oversight dapat lebih penting daripada selisih akurasi kecil.

## 6. Deployment dan aplikasi Streamlit

Model akhir disimpan sebagai `model_terbaik.joblib`; metadata fitur disimpan sebagai `meta_fitur.json`. Aplikasi `app_streamlit.py` memuat model dan menampilkan form, hasil prediksi, serta probabilitas kelas.

Cara menjalankan lokal:

```bash
cd TP4_supervised
python buat_data_contoh.py
python train_compare.py data_akademik_simulasi.csv --target Status --drop NIM
streamlit run app_streamlit.py
```

**Tautan deployment:** belum tersedia karena belum dilakukan deploy ke layanan publik. Status saat ini adalah aplikasi lokal yang teruji alurnya. Belum boleh disebut aplikasi produksi.

## 7. Kesimpulan dan keterbatasan

* Pipeline supervised learning dan aplikasi demo telah berhasil dijalankan pada 600 data simulasi.
* Pada simulasi, SVM RBF merupakan model terbaik berdasarkan urutan hasil CV, dengan hold-out accuracy 0,742 dan F1-macro 0,717.
* Hasil tidak dapat digeneralisasi ke mahasiswa nyata karena data sintetis dibuat secara buatan.
* Data nyata belum dianonimkan atau divalidasi dengan izin penggunaan.
* Potensi bias, drift label status, dan perbedaan antarangkatan atau program studi belum dapat dievaluasi.
* Saran lanjutan: dapatkan dataset akademik dengan persetujuan institusi, lakukan analisis missingness dan distribusi kelas, validasi temporal pada angkatan lama/baru, lalu audit fairness dan mekanisme banding.

## 8. Artefak pengujian

File yang dihasilkan:

* `data_akademik_simulasi.csv`
* `hasil_perbandingan.csv`
* `holdout_metrics.json`
* `confusion_matrix.png`
* `model_terbaik.joblib`
* `meta_fitur.json`

Artefak ini harus ditandai sebagai **SIMULASI** bila dipresentasikan kepada dosen.

## 9. Referensi

1. Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3rd ed.). O'Reilly Media.
2. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
3. Scikit-learn documentation: https://scikit-learn.org/
4. Streamlit documentation: https://docs.streamlit.io/
