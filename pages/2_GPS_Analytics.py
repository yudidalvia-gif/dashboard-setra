import streamlit as st
import pandas as pd
import requests
import time

st.title("TEST 1 TITIK - GPS Analytics")

# 1. Baca langsung dari Spreadsheet kamu - Sheet Engine Off
SHEET_ID = "1BXn6zAea2UGEbR7r9GgqIMzhRxM0vsyw6v_xcGWo6rU"
GID_ENGINE_OFF = "1850446348"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID_ENGINE_OFF}"

st.write("Lagi baca Spreadsheet...")
df = pd.read_csv(URL)
st.write(f"Total baris kebaca: {len(df)}")

# 2. Ambil 1 baris pertama yang LONGLAT-nya keisi
# Kolom LONGLAT di sheet kamu jadi nama kolom 'LONGLAT'
df = df.dropna(subset=["LONGLAT"])
df = df[df["LONGLAT"].str.contains(",", na=False)]

st.write("Contoh 1 baris pertama:")
st.dataframe(df[["LONGLAT"]].head(1))

lonlat = str(df.iloc[0]["LONGLAT"]).strip()
lat, lon = lonlat.split(",")
st.write(f"Koordinat yang dites: Lat {lat}, Lon {lon}")

# 3. Ubah koordinat jadi alamat pakai Nominatim (gratis)
st.write("Lagi tanya alamat ke peta...")
url = f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json&addressdetails=1"
headers = {"User-Agent": "gps-test-app"}
res = requests.get(url, headers=headers, timeout=15).json()

st.success("HASILNYA:")
st.write(res.get("display_name"))
st.write("Detail alamat:")
st.json(res.get("address"))
