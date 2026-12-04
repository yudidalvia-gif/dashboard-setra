st.divider()
st.subheader("TEST 2 - Ada apa di radius 100 meter?")

st.write(f"Lagi cek lingkaran 100 meter dari titik {lat},{lon}...")

# Query lebih simpel, 1x jalan langsung cari semua
query = f"""
[out:json][timeout:25];
nwr(around:100,{lat},{lon})["amenity"~"fuel|motorcycle_repair"];
out center;
nwr(around:100,{lat},{lon})["shop"~"convenience|car_repair|motorcycle_repair"];
out center;
"""

# Coba 2 server Overpass, kalau yang pertama sibuk, pindah ke yang kedua
servers = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter"
]

hasil = []
sukses = False
for server in servers:
    try:
        r = requests.post(server, data={"data": query}, timeout=30)
        # Cek dulu, kalau bukan JSON, skip ke server berikutnya
        if r.status_code == 200 and r.text.strip().startswith("{"):
            hasil = r.json().get("elements", [])
            sukses = True
            st.write(f"Berhasil tanya ke: {server}")
            break
        else:
            st.write(f"Server {server} lagi sibuk, coba pindah...")
    except Exception as e:
        st.write(f"Server {server} gagal: {e}")

if not sukses:
    st.warning("Overpass lagi sibuk semua. Coba Refresh halaman ini 1x lagi ya.")
elif not hasil:
    st.warning("Dalam 100 meter, TIDAK ada Alfamart / SPBU / Bengkel yang ke-detect di peta.")
    st.write("Berarti titik ini kemungkinan: Jalan Raya / Permukiman / Lahan Kosong")
else:
    st.success(f"Ketemu {len(hasil)} tempat dalam 100 meter:")
    for h in hasil:
        tags = h.get("tags", {})
        nama = tags.get("name", "- tidak ada nama -")
        jenis = tags.get("amenity", tags.get("shop", "lainnya"))
        st.write(f"- {nama} | jenis: {jenis}")
