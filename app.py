import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Konverter Bilangan Digital", page_icon="🔢", layout="centered")

st.title("🔢 Aplikasi Konversi Bilangan Digital")
st.write("Tugas PTI - Konversi antara Desimal, Biner, Oktal, dan Heksadesimal.")
st.divider()

# Input pilihan basis asal
basis_asal = st.selectbox(
    "Pilih Jenis Bilangan Asal:",
    ("Desimal (Basis 10)", "Biner (Basis 2)", "Oktal (Basis 8)", "Heksadesimal (Basis 16)")
)

# Input angka dari pengguna
nilai_input = st.text_input("Masukkan Nilai Bilangan:", placeholder="Contoh: 255 atau 1010 atau FF").strip()

# Tombol dan proses konversi
if nilai_input:
    try:
        # Ubah input ke basis 10 (Desimal) terlebih dahulu
        if basis_asal == "Desimal (Basis 10)":
            desimal = int(nilai_input, 10)
        elif basis_asal == "Biner (Basis 2)":
            desimal = int(nilai_input, 2)
        elif basis_asal == "Oktal (Basis 8)":
            desimal = int(nilai_input, 8)
        elif basis_asal == "Heksadesimal (Basis 16)":
            desimal = int(nilai_input, 16)

        # Pastikan bilangan tidak negatif
        if desimal < 0:
            st.warning("⚠️ Masukkan bilangan positif saja.")
        else:
            st.success("✅ Hasil Konversi:")
            
            # Tampilkan hasil dalam 4 kolom/kotak rapi
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Desimal (Basis 10)", value=str(desimal))
                st.metric(label="Oktal (Basis 8)", value=oct(desimal)[2:])
            with col2:
                st.metric(label="Biner (Basis 2)", value=bin(desimal)[2:])
                st.metric(label="Heksadesimal (Basis 16)", value=hex(desimal)[2:].upper())

    except ValueError:
        st.error(f"❌ Format angka '{nilai_input}' tidak valid untuk {basis_asal}!")
else:
    st.info("Silakan masukkan angka pada kolom di atas untuk melihat hasil konversi secara otomatis.")
