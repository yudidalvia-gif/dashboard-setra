st.divider()
st.subheader("TEST 2 - Ada apa di radius 100 meter?")

# 4. Tanya ke Overpass: dalam 100 meter dari titik ini ada apa?
# 100 = radius 100 meter, melingkar dari titik, bukan depan/belakang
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
