import streamlit as st
import pandas as pd
from utils import load_data, style_header, topbar

st.set_page_config(page_title="SETRA - Command Center", page_icon="🚁", layout="wide")
style_header()

if "menu" not in st.session_state:
    st.session_state.menu = "home"

df = load_data()

# ================= HOME =================
if st.session_state.menu == "home":
    topbar("SETRA COMMAND CENTER", "Executive Summary • Punishment • BBM • KPI • Daily Monitoring • PT SETRA PRABA PERKASA")
    st.subheader("📂 Pilih Dashboard")
    st.write("Klik salah satu tombol di bawah ini:")

    if st.button("📕  DASHBOARD PUNISHMENT  -  Analisis pelanggaran, top pelanggar, per OP & per jenis.", use_container_width=True):
        st.session_state.menu = "punishment"
        st.rerun()

    st.write("")
    if st.button("⛽  DASHBOARD RASIO BBM  -  Efisiensi BBM per armada / OP. (Segera)", use_container_width=True, disabled=True):
        pass
    st.write("")
    if st.button("🎯  DASHBOARD KPI  -  Pencapaian target, ranking karyawan & OP. (Segera)", use_container_width=True, disabled=True):
        pass
    st.write("")
    if st.button("📅  DASHBOARD MONITORING DAILY  -  Monitoring harian. (Segera)", use_container_width=True, disabled=True):
        pass

    st.divider()
    st.caption(f"Total baris: {len(df):,} • Sumber: Google Spreadsheet SETRA")

# ================= PUNISHMENT =================
elif st.session_state.menu == "punishment":
    topbar("DASHBOARD PUNISHMENT", "Analisis Pelanggaran • SETRA COMMAND CENTER")

    if st.button("⬅️ Kembali ke Menu Utama"):
        st.session_state.menu = "home"
        st.rerun()

    if df.empty:
        st.warning("Data kosong / gagal load dari Spreadsheet.")
        st.stop()

    # Filter
    st.sidebar.header("🔍 Filter")
    if 'TANGGAL' in df.columns:
        min_date = df['TANGGAL'].min()
        max_date = df['TANGGAL'].max()
        if pd.notna(min_date) and pd.notna(max_date):
            start, end = st.sidebar.date_input("Rentang Tanggal", [min_date.date(), max_date.date()])
            df = df[(df['TANGGAL'].dt.date >= start) & (df['TANGGAL'].dt.date <= end)]
    if 'OPERATING POINT' in df.columns:
        op_list = sorted(df['OPERATING POINT'].dropna().unique().tolist())
        op_pilih = st.sidebar.multiselect("Operating Point", op_list, default=op_list)
        df = df[df['OPERATING POINT'].isin(op_pilih)]
    if 'JENIS PELANGGARAN' in df.columns:
        jenis_list = sorted(df['JENIS PELANGGARAN'].dropna().unique().tolist())
        jenis_pilih = st.sidebar.multiselect("Jenis Pelanggaran", jenis_list, default=jenis_list)
        df = df[df['JENIS PELANGGARAN'].isin(jenis_pilih)]

    total_pun = len(df)
    total_karyawan = df['ID_KARYAWAN'].nunique()
    total_op = df['OPERATING POINT'].nunique() if 'OPERATING POINT' in df.columns else 0
    top_count = df['NAMA'].value_counts().iloc[0] if 'NAMA' in df.columns and len(df)>0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Punishment", f"{total_pun:,}")
    c2.metric("Karyawan Terlibat", f"{total_karyawan:,}")
    c3.metric("Operating Point", f"{total_op}")
    c4.metric("Pelanggaran Terbanyak 1 Orang", f"{top_count}")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📊 Punishment per Operating Point")
        if 'OPERATING POINT' in df.columns:
            st.bar_chart(df['OPERATING POINT'].value_counts().sort_values(ascending=False))
    with col2:
        st.subheader("📊 Punishment per Jenis Pelanggaran")
        if 'JENIS PELANGGARAN' in df.columns:
            st.bar_chart(df['JENIS PELANGGARAN'].value_counts().sort_values(ascending=False))

    st.divider()
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("📈 Trend Punishment Harian")
        if 'TANGGAL' in df.columns:
            st.line_chart(df.groupby(df['TANGGAL'].dt.date).size())
    with col4:
        st.subheader("🏆 Top 10 Pelanggar")
        if 'NAMA' in df.columns:
            st.bar_chart(df['NAMA'].value_counts().head(10).sort_values(ascending=True))

    st.divider()
    st.subheader("📋 Detail Data Punishment")
    st.dataframe(df, use_container_width=True, height=400)
    st.download_button("⬇️ Download Data (CSV)", df.to_csv(index=False).encode('utf-8'), "punishment_filtered.csv", "text/csv")
    st.caption(f"Menampilkan {len(df):,} baris setelah filter • Sumber: Google Spreadsheet SETRA")
