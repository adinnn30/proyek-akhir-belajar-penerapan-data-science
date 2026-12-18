# Proyek Akhir: Prediksi Risiko Dropout Siswa — Jaya Jaya Institut

## 1. Business Understanding & Dataset
Proyek ini bertujuan membantu **Jaya Jaya Institut** memantau performa siswa dan mendeteksi potensi *dropout* lebih awal agar dukungan akademik, konseling, maupun administrasi dapat diberikan secara tepat sasaran.

- **Dataset:** `data.csv` (4.424 baris, 37 kolom, tanpa *missing values*).
- **Target Klasifikasi Biner:** `Dropout` (`1`) vs `Non-Dropout` (`0`, menggabungkan `Enrolled` dan `Graduate`).
  - **Dropout:** 1.421 siswa (32,12%)
  - **Non-Dropout:** 3.003 siswa (67,88%)
- **Catatan:** Hasil visualisasi dan skor probabilitas model digunakan sebagai alat bantu deteksi dini dan prioritas pendampingan, bukan pengganti pertimbangan manusia atau klaim sebab-akibat.

## 2. Dashboard Metabase
Dashboard monitoring dibuat di Metabase menggunakan grafik visual (bukan tabel saja) untuk meninjau faktor penting terkait performa dan *dropout* siswa, seperti status pembayaran UKT, beasiswa, capaian unit lulus semester 1 dan 2, serta program studi.

- **Tangkapan Layar Dashboard:** `iamaie_dicoding-dashboard1` dan `iamaie_dicoding-dashboard2`
- **Database Metabase:** `metabase.db.mv.db`
- **Kredensial Login Metabase:**
  - **Email:** `adindaintanerlita@gmail.com`
  - **Password:** `RoronoaZoro30`

## 3. Solusi Machine Learning & Prototype Streamlit
Model klasifikasi biner **Logistic Regression** disimpan pada `model/dropout_model.joblib` dan digunakan pada prototipe aplikasi `app.py`.

- **Performa Evaluasi Model:** ROC-AUC `0,9315` dan PR-AUC `0,9025` pada data uji (pada *threshold* `0,40` untuk kelas *Dropout*: Precision `0,84`, Recall `0,80`, F1-Score `0,82`).
- **Langkah Menjalankan Prototype Secara Lokal:**
  1. Pasang dependensi:
     ```bash
     pip install -r requirements.txt
     ```
  2. Jalankan aplikasi Streamlit:
     ```bash
     streamlit run app.py
     ```
- **Tautan Streamlit Community Cloud:** *(tambahkan URL aplikasi Streamlit Cloud di sini setelah proses deploy selesai)*

## 4. Berkas Pendukung & Video Demo
- `app.py` — Aplikasi prototipe prediksi *dropout* berbasis Streamlit.
- `notebook.ipynb` — Notebook EDA, pembandingan & evaluasi model, serta pembahasan.
- `requirements.txt` — Daftar pustaka Python yang dibutuhkan.
- `model/dropout_model.joblib` — Model klasifikasi terlatih.
- `metabase.db.mv.db` — Berkas database instance Metabase.
- `iamaie_dicoding-dashboard1` & `iamaie_dicoding-dashboard2` — Gambar dashboard.
- `iamaie_dicoding-video` — Video demonstrasi proyek.

## 5. Conclusion
Tingkat *dropout* pada dataset Jaya Jaya Institut tercatat **32,12%** (1.421 dari 4.424 siswa) dengan perbedaan yang jelas berdasarkan status pembayaran UKT, kepemilikan beasiswa, serta rata-rata unit lulus pada semester 1 dan 2. Model *Logistic Regression* menunjukkan performa yang solid (`ROC-AUC 0,9315`, `PR-AUC 0,9025`) sehingga dapat dimanfaatkan bersama prototipe Streamlit dan dashboard Metabase untuk membantu pemetaan risiko lebih awal.

## 6. Action Items
1. **Deteksi Dini Akhir Semester 1 & 2:** Gunakan skor risiko dari prototipe Streamlit serta pemantauan status pembayaran UKT pada akhir semester 1 dan 2 untuk memprioritaskan sesi perwalian dan konseling lebih awal.
2. **Skema Pembayaran & Bantuan Finansial Tepat Sasaran:** Sediakan opsi cicilan/penjadwalan UKT serta evaluasi penerima beasiswa bagi mahasiswa dengan kendala biaya atau tunggakan.
3. **Bimbingan Akademik Fokus Mata Kuliah:** Berikan kelas tambahan atau pendampingan belajar bagi mahasiswa dengan jumlah unit lulus rendah agar tingkat kelulusan mata kuliah meningkat.
