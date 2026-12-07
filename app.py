import streamlit as st
import pandas as pd

st.title("Dashboard Peminjaman Buku")
st.write("Monitoring Peminjaman Buku Perpustakaan")

# Membaca data
data = pd.read_csv("peminjaman_buku.csv")

# Sidebar filter
st.sidebar.header("Filter Data")

kategori = st.sidebar.selectbox(
    "Pilih Kategori",
    ["Semua"] + list(data["Kategori"].unique())
)

status = st.sidebar.selectbox(
    "Pilih Status",
    ["Semua", "Dipinjam", "Kembali"]
)

# Filter
hasil = data.copy()

if kategori != "Semua":
    hasil = hasil[hasil["Kategori"] == kategori]

if status != "Semua":
    hasil = hasil[hasil["Status"] == status]

# Ringkasan
st.subheader("Ringkasan Peminjaman")

col1, col2, col3 = st.columns(3)

col1.metric("Total Transaksi", len(hasil))
col2.metric("Sedang Dipinjam", len(hasil[hasil["Status"] == "Dipinjam"]))
col3.metric("Sudah Kembali", len(hasil[hasil["Status"] == "Kembali"]))

# Grafik kategori
st.subheader("Peminjaman Berdasarkan Kategori")
st.bar_chart(hasil["Kategori"].value_counts())

# Grafik status
st.subheader("Status Peminjaman")
st.bar_chart(hasil["Status"].value_counts())

# Tabel
st.subheader("Data Peminjaman Buku")
st.dataframe(hasil, use_container_width=True)

st.caption("Sumber: Data simulasi peminjaman buku, November 2026.")