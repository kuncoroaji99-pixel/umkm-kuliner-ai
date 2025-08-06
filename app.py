import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="UMKM Kuliner AI Suite", layout="wide")

st.title("🧠 UMKM Kuliner AI Tools")
st.markdown("Suite 5-in-1 untuk meningkatkan efisiensi dan keuntungan bisnis kuliner Anda.")

# Sidebar Navigation
selected_tool = st.sidebar.radio("Pilih Fitur:", (
    "Prediksi Menu Populer",
    "Rekomendasi Bundling Menu",
    "Penyesuaian Harga Dinamis",
    "Prediksi Waktu Ramai",
    "Analisis Reputasi Rasa"
))

if selected_tool == "Prediksi Menu Populer":
    st.header("📊 Prediksi Menu Populer")
    st.write("Unggah data transaksi historis Anda (CSV):")
    file = st.file_uploader("Upload file", type=["csv"])

    if file:
        df = pd.read_csv(file)
        top_menu = df['menu'].value_counts().head(5).reset_index()
        top_menu.columns = ['Menu', 'Jumlah Terjual']
        st.write("### Menu Terlaris:")
        st.bar_chart(top_menu.set_index('Menu'))

elif selected_tool == "Rekomendasi Bundling Menu":
    st.header("📦 Rekomendasi Bundling Menu")
    st.write("Unggah data transaksi (1 baris = 1 transaksi dengan beberapa item):")
    file = st.file_uploader("Upload file", type=["csv"], key="bundling")

    if file:
        df = pd.read_csv(file)
        # Placeholder: tampilkan data awal
        st.write(df.head())
        st.info("AI akan mempelajari kombinasi item yang sering dibeli bersamaan.")

elif selected_tool == "Penyesuaian Harga Dinamis":
    st.header("💰 Penyesuaian Harga Dinamis")
    st.write("Masukkan harga saat ini dan margin yang diinginkan:")
    menu = st.text_input("Nama Menu")
    harga = st.number_input("Harga Saat Ini", min_value=0.0, step=100.0)
    margin = st.slider("Margin Target (%)", 0, 100, 30)

    if menu and harga:
        harga_rekomendasi = harga * (1 + margin / 100)
        st.success(f"Rekomendasi harga: Rp {harga_rekomendasi:,.0f}")

elif selected_tool == "Prediksi Waktu Ramai":
    st.header("📅 Prediksi Waktu Ramai")
    st.write("Unggah data waktu transaksi Anda:")
    file = st.file_uploader("Upload file", type=["csv"], key="jamramai")

    if file:
        df = pd.read_csv(file, parse_dates=['waktu'])
        df['jam'] = df['waktu'].dt.hour
        jam_terlaris = df['jam'].value_counts().sort_index()
        st.line_chart(jam_terlaris)
        st.info("Grafik di atas menunjukkan jam paling sibuk berdasarkan data historis.")

elif selected_tool == "Analisis Reputasi Rasa":
    st.header("🌟 Analisis Reputasi Rasa")
    st.write("Unggah data ulasan pelanggan Anda:")
    file = st.file_uploader("Upload file", type=["csv"], key="review")

    if file:
        df = pd.read_csv(file)
        if 'review' in df.columns:
            positif = df['review'].str.contains("enak|lezat|mantap|rekomendasi", case=False).sum()
            negatif = df['review'].str.contains("asin|pahit|tidak enak|kecewa", case=False).sum()
            st.metric("Ulasan Positif", positif)
            st.metric("Ulasan Negatif", negatif)
            st.write("### Sampel Ulasan")
            st.dataframe(df.head())
        else:
            st.warning("Kolom 'review' tidak ditemukan dalam file Anda.")
