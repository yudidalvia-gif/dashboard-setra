import re
import requests

# Langkah 1: Ambil koordinat dari link
link = "https://www.google.com/maps/search/?api=1&query=-6.930200,109.123720"
lat, lon = re.search(r"query=(-?[\d.]+),(-?[\d.]+)", link).groups()
print(lat, lon) # hasilnya -6.930200 , 109.123720

# Langkah 2: Tanya ke peta gratis (Nominatim) -> alamatnya apa?
url = f"https://nominatim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json"
headers = {"User-Agent": "belajar-gps"}
data = requests.get(url, headers=headers).json()
print(data['display_name'])
# Nanti keluar: Jalan apa, Kecamatan apa, Kab/Kota apa
