import streamlit as st
import pandas as pd
import requests
import time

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

# 4. Tanya ke Overpass: dalam 100 meter dari titik ini ada apa?
overpass_url = "https://overpass-api.de/api/interpreter"
query = f"""
[out:json][timeout:25];
(
  node(around:100,{lat},{lon})["amenity"="fuel"];
  node(around:100,{lat},{lon})["shop"="convenience"];
  node(around:100,{lat},{lon})["shop"="car_repair"];
  node(around:100,{lat},{lon})["amenity"="motorcycle_repair"];
  node(around:100,{lat},{lon})["shop"="motorcycle_repair"];
  way(around:100,{lat},{lon})["amenity"="fuel"];
  way(around:100,{lat},{lon})["shop"="convenience"];
  way(around:100,{lat},{lon})["shop"="car_repair"];
);
out center;
"""

st.write(f"Lagi cek lingkaran 100 meter dari titik {lat},{lon}...")
try:
    r = requests.post(overpass_url, data={"data": query}, timeout=30).json()
    hasil = r.get("elements", [])
    
    if not hasil:
        st.warning("Dalam 100 meter, TIDAK ada Alfamart / SPBU / Bengkel yang ke-detect di peta.")
        st.write("Berarti titik ini kemungkinan: Jalan Raya / Permukiman / Lahan Kosong")
    else:
        st.success(f"Ketemu {len(hasil)} tempat dalam 100 meter:")
        for h in hasil:
            tags = h.get("tags", {})
            nama = tags.get("name", "- tidak ada nama -")
            jenis = tags.get("amenity", tags.get("shop", "lainnya"))
            st.write(f"- {nama} | jenis: {jenis}")
except Exception as e:
    st.error(f"Gagal nanya ke Overpass: {e}")
