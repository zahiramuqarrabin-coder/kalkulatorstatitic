import streamlit as st

# Judul aplikasi
st.title("Kalkulator Sederhana")

# Penjelasan singkat
st.write("Masukkan dua angka dan pilih operasi:")

# Input angka
angka1 = st.number_input("Angka pertama", value=0.0)
angka2 = st.number_input("Angka kedua", value=0.0)

# Pilih operasi
operasi = st.selectbox("Pilih operasi", ["+", "-", "*", "/"])

# Tombol hitung
if st.button("Hitung"):
    try:
        if operasi == "+":
            hasil = angka1 + angka2
        elif operasi == "-":
            hasil = angka1 - angka2
        elif operasi == "*":
            hasil = angka1 * angka2
        elif operasi == "/":
            if angka2 == 0:
                hasil = "Error: Tidak bisa dibagi 0!"
            else:
                hasil = angka1 / angka2
        st.success(f"Hasil: {hasil}")
    except Exception as e:
        st.error(f"Terjadi kesalahan: {e}")
