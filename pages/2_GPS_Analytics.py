import streamlit as st
import pandas as pd
import requests
import math
import time

st.title("GPS Analytics - Sedang Dalam Pengembangan")

# 1. Baca Spreadsheet - Sheet Engine Off
SHEET_ID = "1BXn6zAea2UGEbR7r9GgqIMzhRxM0vsyw6v_xcGWo6rU"
GID_ENGINE_OFF = "1850446348"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={GID_ENGINE_OFF}"

st.write("Lagi baca Spreadsheet...")
df = pd.read_csv(URL)
df = df.dropna(subset=["LONGLAT"])
df = df[df["LONGLAT"].str.contains(",", na=False)]
st.write(f"Total baris kebaca: {len(df)}")
st.write("Kita tes 10 baris pertama dulu ya...")

headers = {"User-Agent": "gps-test-app"}

# 2. Fungsi buat cek 100 meter pakai Nominatim
def cek_100_meter(lat_f, lon_f):
    d = 0.0009
    min_lat = lat_f - d
    max_lat = lat_f + d
    min_lon = lon_f - d / math.cos(math.radians(lat_f))
    max_lon = lon_f + d / math.cos(math.radians(lat_f))
    viewbox = f"{min_lon},{max_lat},{max_lon},{min_lat}"
    
    ketemu = []
    for kata in ["SPBU", "Alfamart", "Indomaret", "bengkel"]:
        try:
            q_url = f"https://nominatim.openstreetmap.org/search?format=json&q={kata}&viewbox={viewbox}&bounded=1&limit=3"
            r = requests.get(q_url, headers=headers, timeout=15).json()
            for item in r:
                ketemu.append(item.get("display_name","").split(",")[0])
        except:
            pass
        time.sleep(0.5)
    # Hapus duplikat
    ketemu = list(dict.fromkeys(ketemu))
    return ketemu

# 3. Loop 10 titik
hasil_all = []
progress = st.progress(0)
status = st.empty()

for i in range(10):
    row = df.iloc[i]
    lonlat = str(row["LONGLAT"]).strip()
    try:
        lat_s, lon_s = lonlat.split(",")
        lat_f = float(lat_s)
        lon_f = float(lon_s)
    except:
        continue

    status.write(f"Lagi cek titik {i+1}/10 : {lonlat} ...")
    
    # A. Alamat
    try:
        url = f"https://nominatim.openstreetmap.org/reverse?lat={lat_s}&lon={lon_s}&format=json"
        res = requests.get(url, headers=headers, timeout=15).json()
        alamat = res.get("display_name", "-")
    except:
        alamat = "Gagal ambil alamat"
    time.sleep(1)

    # B. Cek 100 meter
    ketemu = cek_100_meter(lat_f, lon_f)
    if not ketemu:
        kategori = "Jalan / Permukiman / Lainnya"
        detail = "-"
    else:
        detail = ", ".join(ketemu)
        # Tentukan kategori dari nama yang ketemu
        gabung = detail.lower()
        if "spbu" in gabung or "pertamina" in gabung:
            kategori = "SPBU"
        elif "alfamart" in gabung or "indomaret" in gabung:
            kategori = "Minimarket"
        elif "bengkel" in gabung:
            kategori = "Bengkel"
        else:
            kategori = "Tempat Lain"
    
    hasil_all.append({
        "No": i+1,
        "LONGLAT": lonlat,
        "Alamat": alamat,
        "Kategori (100m)": kategori,
        "Detail 100m": detail
    })
    progress.progress((i+1)/10)

status.write("Selesai!")
st.success("HASIL 10 TITIK:")

df_hasil = pd.DataFrame(hasil_all)
st.dataframe(df_hasil, use_container_width=True)

st.subheader("Ringkasan:")
st.write(df_hasil["Kategori (100m)"].value_counts())
