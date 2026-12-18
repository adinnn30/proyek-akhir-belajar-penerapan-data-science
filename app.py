import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Prediksi Risiko Dropout Siswa - Jaya Jaya Institut", layout="wide")

@st.cache_resource
def load_model():
    return joblib.load("model/dropout_model.joblib")

@st.cache_data
def load_sample_data():
    df = pd.read_csv("data/data.csv", sep=";")
    return df.drop(columns=["Status"])

st.title("Prediksi Risiko Dropout Siswa — Jaya Jaya Institut")
st.caption("Alat bantu deteksi dini untuk mendukung bimbingan akademik dan konseling mahasiswa (bukan keputusan otomatis).")

model = load_model()
sample_df = load_sample_data()
default_row = sample_df.iloc[0].to_dict()

with st.sidebar:
    st.header("Pengaturan & Input Utama")
    threshold = st.slider("Ambang Batas Probabilitas Dropout", min_value=0.10, max_value=0.90, value=0.40, step=0.05)
    st.divider()
    st.subheader("Data Keuangan dan Akademik Utama")
    tuition_ok = st.selectbox("Pembayaran UKT Tepat Waktu (Tuition fees up to date)", options=[1, 0], format_func=lambda x: "Ya (1)" if x == 1 else "Tidak (0)", index=0 if int(default_row["Tuition_fees_up_to_date"]) == 1 else 1)
    debtor = st.selectbox("Status Tunggakan (Debtor)", options=[0, 1], format_func=lambda x: "Tidak (0)" if x == 0 else "Ya (1)", index=1 if int(default_row["Debtor"]) == 1 else 0)
    scholarship = st.selectbox("Penerima Beasiswa (Scholarship holder)", options=[0, 1], format_func=lambda x: "Tidak (0)" if x == 0 else "Ya (1)", index=1 if int(default_row["Scholarship_holder"]) == 1 else 0)
    age = st.number_input("Usia Saat Masuk (Age at enrollment)", min_value=16, max_value=75, value=int(default_row["Age_at_enrollment"]))
    course_opts = sorted(sample_df["Course"].unique().tolist())
    course = st.selectbox("Kode Program Studi (Course)", options=course_opts, index=course_opts.index(int(default_row["Course"])))

col1, col2 = st.columns(2)
with col1:
    st.subheader("Performa Semester 1")
    u1_enr = st.number_input("Unit Diambil Sem 1", min_value=0, max_value=30, value=int(default_row["Curricular_units_1st_sem_enrolled"]))
    u1_app = st.number_input("Unit Lulus Sem 1", min_value=0, max_value=30, value=int(default_row["Curricular_units_1st_sem_approved"]))
    u1_grd = st.number_input("Rata-rata Nilai Sem 1 (0-20)", min_value=0.0, max_value=20.0, value=float(default_row["Curricular_units_1st_sem_grade"]), step=0.5)

with col2:
    st.subheader("Performa Semester 2")
    u2_enr = st.number_input("Unit Diambil Sem 2", min_value=0, max_value=30, value=int(default_row["Curricular_units_2nd_sem_enrolled"]))
    u2_app = st.number_input("Unit Lulus Sem 2", min_value=0, max_value=30, value=int(default_row["Curricular_units_2nd_sem_approved"]))
    u2_grd = st.number_input("Rata-rata Nilai Sem 2 (0-20)", min_value=0.0, max_value=20.0, value=float(default_row["Curricular_units_2nd_sem_grade"]), step=0.5)

input_dict = default_row.copy()
input_dict.update({
    "Tuition_fees_up_to_date": tuition_ok,
    "Debtor": debtor,
    "Scholarship_holder": scholarship,
    "Age_at_enrollment": age,
    "Course": course,
    "Curricular_units_1st_sem_enrolled": u1_enr,
    "Curricular_units_1st_sem_approved": u1_app,
    "Curricular_units_1st_sem_grade": u1_grd,
    "Curricular_units_2nd_sem_enrolled": u2_enr,
    "Curricular_units_2nd_sem_approved": u2_app,
    "Curricular_units_2nd_sem_grade": u2_grd,
})

input_df = pd.DataFrame([input_dict])[sample_df.columns]

if st.button("Prediksi Risiko Dropout", type="primary"):
    proba_dropout = float(model.predict_proba(input_df)[0, 1])
    pred_label = "Berisiko Dropout" if proba_dropout >= threshold else "Non-Dropout (Risiko Lebih Rendah)"

    st.divider()
    m1, m2, m3 = st.columns(3)
    m1.metric("Probabilitas Dropout", f"{proba_dropout:.2%}")
    m2.metric("Ambang Batas", f"{threshold:.2%}")
    m3.metric("Status Prediksi", pred_label)

    if proba_dropout >= threshold:
        st.warning("Siswa teridentifikasi memiliki risiko dropout di atas ambang batas. Disarankan tindak lanjut berupa bimbingan akademik, konseling, atau pendampingan administrasi/UKT.")
    else:
        st.success("Probabilitas dropout berada di bawah ambang batas. Tetap pantau perkembangan akademik secara berkala.")
