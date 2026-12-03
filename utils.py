import streamlit as st
import pandas as pd
import os

SHEET_ID = "1U2pNGXMfffHxeOF3cXS9ba54TTuqf2q61he-qfX0bSo"
GID_PUNISHMENT = "0"

@st.cache_data(ttl=60)
def load_data():
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID_PUNISHMENT}"
    try:
        df = pd.read_csv(url)
    except Exception as e:
        st.error(f"Gagal ambil dari Spreadsheet: {e}")
        return pd.DataFrame()
    df.columns = [str(c).strip().upper() for c in df.columns]
    rename_map = {}
    for c in df.columns:
        if "TGL" in c or "TANGGAL" in c:
            rename_map[c] = "TANGGAL"
        if "OPERATING" in c or c == "OP":
            rename_map[c] = "OPERATING POINT"
        if "PELANGGARAN" in c:
            rename_map[c] = "JENIS PELANGGARAN"
        if "NAMA" in c:
            rename_map[c] = "NAMA"
        if "NIK" in c:
            rename_map[c] = "NIK"
    df = df.rename(columns=rename_map)
    df = df.loc[:, ~df.columns.duplicated()]
    if 'ID_KARYAWAN' not in df.columns:
        if 'NIK' in df.columns:
            df['ID_KARYAWAN'] = df['NIK'].astype(str)
        elif 'NAMA' in df.columns:
            df['ID_KARYAWAN'] = df['NAMA'].astype(str)
        else:
            df['ID_KARYAWAN'] = df.index.astype(str)
    if 'TANGGAL' in df.columns:
        df['TANGGAL'] = pd.to_datetime(df['TANGGAL'], errors='coerce')
    return df

def style_header():
    st.markdown("""
    <style>
    .block-container {padding-top: 2rem !important; padding-bottom: 1rem;}
    div[data-testid="stMetric"] {background: #f8f9ff; border: 1px solid #e0e7ff; border-radius: 12px; padding: 12px;}
    .top-title {font-size: 32px !important; font-weight: 800; line-height: 1.2; margin: 0; padding-top: 10px; color: #111;}
    .top-sub {font-size: 14px; color: #666; margin-top: 4px;}
    </style>
    """, unsafe_allow_html=True)

def topbar(title, subtitle):
    if os.path.exists("LOGO.png"):
        st.image("LOGO.png", width=150)
    else:
        st.write("🚁")
    st.markdown(f'<div class="top-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="top-sub">{subtitle}</div>', unsafe_allow_html=True)
    st.divider()