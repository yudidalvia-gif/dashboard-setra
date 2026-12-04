import streamlit as st
import pandas as pd
import requests
import math

st.title("TEST 1 TITIK - GPS Analytics")

# 1. Baca langsung dari Spreadsheet - Sheet Engine Off
SHEET_ID = "1BXn6zAea2UGEbR7r9GgqIMzhRxM0vsyw6v_xcGWo6rU"
GID_ENGINE_OFF = "1850446348"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID_ENGINE_OFF}"

st.write("Lagi baca Spreadsheet...")
df = pd.read_csv(URL)
st.write(f"Total baris kebaca: {len(df)}")

# 2. Ambil 1 baris pertama yang LONGLAT-nya keisi
df = df.dropna(subset=["LONGLAT"])
df = df[df["LONGLAT"].str.contains(",", na=False)]

st.write("Contoh 1 baris pertama:")
st.dataframe(df[["LONGLAT"]].head(1))

lonlat = str(df.iloc[0]["LONGLAT"]).strip()
lat, lon = lonlat.split(",")
lat_f = float(lat)
lon_f = float(lon)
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

st.divider()
st.subheader("TEST 2 - Ada apa di radius 100 meter?")

st.write(f"Lagi cek lingkaran 100 meter dari titik {lat},{lon}...")

# Hitung kotak 100 meter di sekeliling titik (100m = 0.0009 derajat)
# Ini trik biar kita bisa tanya ke Nominatim pakai viewbox
d = 0.0009
min_lat = lat_f - d
max_lat = lat_f + d
min_lon = lon_f - d / math.cos(math.radians(lat_f))
max_lon = lon_f + d / math.cos(math.radians(lat_f))
viewbox = f"{min_lon},{max_lat},{max_lon},{min_lat}"

# Kita cari 1-1: SPBU, Alfamart, Indomaret, Bengkel
kata_kunci = ["SPBU", "Alfamart", "Indomaret", "bengkel", "Pertamina", "Indomaret"]
ketemu = []

for kata in kata_kunci:
    try:
        q_url = f"https://nominatim.openstreetmap.org/search?format=json&q={kata}&viewbox={viewbox}&bounded=1&limit=5"
        r = requests.get(q_url, headers=headers, timeout=15).json()
        for item in r:
            ketemu.append(f"{item.get('display_name','').split(',')[0]} | dicari pakai kata: {kata}")
    except Exception as e:
        st.write(f"Gagal cari {kata}: {e}")

# Hapus duplikat
ketemu = list(dict.fromkeys(ketemu))

if not ketemu:
    st.warning("Dalam 100 meter, TIDAK ada Alfamart / SPBU / Bengkel yang ke-detect di peta.")
    st.write("Berarti titik ini kemungkinan: Jalan Raya / Permukiman / Lahan Kosong")
else:
    st.success(f"Ketemu {len(ketemu)} tempat dalam 100 meter:")
    for k in ketemu:
        st.write(f"- {k}")
