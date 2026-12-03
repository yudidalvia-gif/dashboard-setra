import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Monitoring Operation SETRA", layout="wide")
st.image("LOGO.png", width=300)
st.title("PT SETRA PRABA PERKASA")
st.subheader("Dashboard Monitoring Punishment")

SHEET_ID = "1U2pNGXMfffHxeOF3cXS9ba54TTuqf2q61he-qfX0bSo"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid=0"

@st.cache_data(ttl=60)
def load_data():
    df = pd.read_csv(URL)
    df.columns = [c.strip().upper() for c in df.columns]
    if 'NO' in df.columns:
        df = df.drop(columns=['NO'])
    bulan_map = {
        'Januari': 'January', 'Februari': 'February', 'Maret': 'March',
        'April': 'April', 'Mei': 'May', 'Juni': 'June',
        'Juli': 'July', 'Agustus': 'August', 'September': 'September',
        'Oktober': 'October', 'November': 'November', 'Desember': 'December'
    }
    df['TANGGAL'] = df['TANGGAL'].astype(str)
    for indo, eng in bulan_map.items():
        df['TANGGAL'] = df['TANGGAL'].str.replace(indo, eng, regex=False)
    df['TANGGAL_SORT'] = pd.to_datetime(df['TANGGAL'], errors='coerce')
    df = df.sort_values('TANGGAL_SORT', ascending=False)
    df['NAMA'] = df['NAMA'].astype(str).str.strip().str.upper()
    df['NIK'] = df['NIK'].astype(str).str.strip()
    df['ID_KARYAWAN'] = df.apply(lambda x: x['NIK'] if x['NIK'] not in ['nan', '', 'None'] else x['NAMA'], axis=1)
    return df

try:
    df = load_data()
except:
    st.error("Gagal ambil data dari Google Sheets.")
    st.stop()

st.success(f"Data berhasil diambil! Total {len(df)} pelanggaran dari Google Sheets.")

st.sidebar.header("Filter")
tahun_pilih = st.sidebar.multiselect("Tahun", sorted(df['TAHUN'].dropna().unique()), default=sorted(df['TAHUN'].dropna().unique()))
bulan_pilih = st.sidebar.multiselect("Bulan", sorted(df['BULAN'].dropna().unique()), default=sorted(df['BULAN'].dropna().unique()))
jenispelanggaran_pilih = st.sidebar.multiselect("Jenis Pelanggaran", sorted(df['JENIS PELANGGARAN'].dropna().unique()), default=sorted(df['JENIS PELANGGARAN'].dropna().unique()))
vendor_pilih = st.sidebar.multiselect("Vendor", sorted(df['VENDOR'].dropna().unique()), default=sorted(df['VENDOR'].dropna().unique()))

df_f = df[(df['TAHUN'].isin(tahun_pilih)) & (df['BULAN'].isin(bulan_pilih)) & (df['VENDOR'].isin(vendor_pilih)) & (df["JENIS PELANGGARAN"].isin(jenispelanggaran_pilih))]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Pelanggaran", len(df_f))
c2.metric("Total Karyawan Terlibat", df_f['ID_KARYAWAN'].nunique())
c3.metric("Total SP 1", len(df_f[df_f['TINGKAT PELANGGARAN'].astype(str).str.contains("SP 1", na=False)]))
c4.metric("Total Surat Teguran", len(df_f[df_f['TINGKAT PELANGGARAN'].astype(str).str.contains("TEGURAN", na=False)]))

# --- GRAFIK 1 & 2 ---
col_a, col_b = st.columns(2)
with col_a:
    # 1. JUDUL DIGANTI JADI TREND TINGKAT PELANGGARAN
    d1 = df_f['TINGKAT PELANGGARAN'].value_counts().reset_index()
    d1.columns = ['TINGKAT PELANGGARAN', 'count']
    fig1 = px.bar(d1, x='TINGKAT PELANGGARAN', y='count', title='Trend Tingkat Pelanggaran', color='TINGKAT PELANGGARAN', text='count')
    fig1.update_traces(textposition='outside') # Angka di atas bar
    fig1.update_layout(showlegend=False) # HILANGIN LEGEND YANG DI-X
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    d2 = df_f['JENIS PELANGGARAN'].value_counts().reset_index()
    d2.columns = ['JENIS PELANGGARAN', 'count']
    fig2 = px.bar(d2, x='JENIS PELANGGARAN', y='count', title='Pelanggaran per Jenis (REGULER vs SISTEM)', color='JENIS PELANGGARAN', text='count')
    fig2.update_traces(textposition='outside')
    fig2.update_layout(showlegend=False) # HILANGIN LEGEND YANG DI-X
    st.plotly_chart(fig2, use_container_width=True)

col_c, col_d = st.columns(2)
with col_c:
    top_op = df_f['OPERATING POINT'].value_counts().head(10).reset_index()
    top_op.columns = ['OPERATING POINT', 'count']
    fig3 = px.bar(top_op, x='count', y='OPERATING POINT', orientation='h', title='Top 10 Operating Point Terbanyak Pelanggaran', text='count')
    fig3.update_traces(textposition='outside')
    fig3.update_layout(showlegend=False)
    st.plotly_chart(fig3, use_container_width=True)

with col_d:
    d4 = df_f['JABATAN'].value_counts().reset_index()
    d4.columns = ['JABATAN', 'count']
    fig4 = px.bar(d4, x='JABATAN', y='count', title='Pelanggaran per Jabatan', color='JABATAN', text='count')
    fig4.update_traces(textposition='outside')
    fig4.update_layout(showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

st.write("### Detail Data Pelanggaran")
df_tampil = df_f.drop(columns=['TANGGAL_SORT', 'ID_KARYAWAN'], errors='ignore')
st.dataframe(df_tampil, use_container_width=True)

st.write("### Karyawan Paling Sering Melanggar")
top_nama = df_f.groupby(['NAMA','OPERATING POINT']).size().reset_index(name='JUMLAH').sort_values('JUMLAH', ascending=False).head(10)
st.dataframe(top_nama, use_container_width=True)
