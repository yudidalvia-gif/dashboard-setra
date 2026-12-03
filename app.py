import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Monitoring Operation SETRA", layout="wide")

# --- DESIGN CANTIK ---
st.markdown("""
<style>
    /* Hilangin padding atas biar rapet */
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    /* Header */
    .header-box {
        background: linear-gradient(90deg, #0B2E4F 0%, #1B5A7A 100%);
        padding: 20px 25px; border-radius: 15px; color: white;
        display: flex; align-items: center; gap: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15); margin-bottom: 20px;
    }
    .header-box h1 { margin: 0; font-size: 28px; }
    .header-box p { margin: 2px 0 0 0; opacity: 0.85; font-size: 15px; }
    /* Kartu KPI */
    div[data-testid="stMetric"] {
        background: white; padding: 15px; border-radius: 12px;
        border-left: 5px solid #1B5A7A;
        box-shadow: 0 2px 10px rgba(0,0,0,0.07);
    }
    div[data-testid="stMetric"] label { color: #666; font-size: 13px; }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] { color: #0B2E4F; font-size: 28px; }
    /* Judul section */
    h3 { color: #0B2E4F; border-left: 5px solid #F2A900; padding-left: 10px; }
    /* Kotak chart */
    div[data-testid="stPlotlyChart"] {
        background: white; padding: 10px; border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.07);
    }
    /* Sidebar */
    section[data-testid="stSidebar"] { background-color: #0B2E4F; }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3, section[data-testid="stSidebar"] label { color: white !important; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
col_logo, col_judul = st.columns([1, 4])
with col_logo:
    st.image("LOGO.png", width=180)
with col_judul:
    st.markdown("""
    <div class="header-box">
        <div>
            <h1>PT SETRA PRABA PERKASA</h1>
            <p>Dashboard Monitoring Punishment • Operation</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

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

st.sidebar.header("🔍 Filter")
tahun_pilih = st.sidebar.multiselect("Tahun", sorted(df['TAHUN'].dropna().unique()), default=sorted(df['TAHUN'].dropna().unique()))
bulan_pilih = st.sidebar.multiselect("Bulan", sorted(df['BULAN'].dropna().unique()), default=sorted(df['BULAN'].dropna().unique()))
jenispelanggaran_pilih = st.sidebar.multiselect("Jenis Pelanggaran", sorted(df['JENIS PELANGGARAN'].dropna().unique()), default=sorted(df['JENIS PELANGGARAN'].dropna().unique()))
vendor_pilih = st.sidebar.multiselect("Vendor", sorted(df['VENDOR'].dropna().unique()), default=sorted(df['VENDOR'].dropna().unique()))

df_f = df[(df['TAHUN'].isin(tahun_pilih)) & (df['BULAN'].isin(bulan_pilih)) & (df['VENDOR'].isin(vendor_pilih)) & (df["JENIS PELANGGARAN"].isin(jenispelanggaran_pilih))]

def hitung_jenis(keyword):
    return len(df_f[df_f['JENIS PELANGGARAN'].astype(str).str.contains(keyword, case=False, na=False)])

st.write("### 📊 Ringkasan Pelanggaran")
k1, k2, k3 = st.columns(3)
k1.metric("Total Pelanggaran", len(df_f))
k2.metric("Total Karyawan Terlibat", df_f['ID_KARYAWAN'].nunique())
k3.metric("Total Pelanggaran Jenis Rasio BBM", hitung_jenis("RASIO BBM"))

k4, k5, k6 = st.columns(3)
k4.metric("Total Pelanggaran Jenis GPS", hitung_jenis("GPS"))
k5.metric("Total Pelanggaran Jenis System", hitung_jenis("SYSTEM"))
k6.metric("Total Pelanggaran Jenis Reguler", hitung_jenis("REGULER"))

st.write("### 📈 Record Punishment")
df_chart = df_f.dropna(subset=['TANGGAL_SORT']).copy()
df_chart['BULAN_ANGKA'] = df_chart['TANGGAL_SORT'].dt.month
df_chart['TANGGAL_HARI'] = df_chart['TANGGAL_SORT'].dt.day

WARNA = "#1B5A7A"
WARNA_PIE = ["#0B2E4F", "#1B5A7A", "#F2A900", "#2ECC71", "#E74C3C", "#9B59B6"]

col_new1, col_new2 = st.columns(2)
with col_new1:
    d_ytd = df_chart.groupby('BULAN_ANGKA').size().reset_index(name='count')
    d_ytd = d_ytd.sort_values('BULAN_ANGKA')
    fig_ytd = px.bar(d_ytd, x='BULAN_ANGKA', y='count', title='Trend Record Punishment YTD', color_discrete_sequence=[WARNA], text='count')
    fig_ytd.update_traces(textposition='outside')
    fig_ytd.update_layout(showlegend=False, plot_bgcolor='white', paper_bgcolor='white')
    st.plotly_chart(fig_ytd, use_container_width=True)

with col_new2:
    if len(df_chart) > 0:
        bulan_terakhir = df_chart['BULAN_ANGKA'].max()
        df_curr = df_chart[df_chart['BULAN_ANGKA'] == bulan_terakhir]
        d_curr = df_curr['JENIS PELANGGARAN'].value_counts().reset_index()
        d_curr.columns = ['JENIS PELANGGARAN', 'count']
        fig_curr = px.pie(d_curr, names='JENIS PELANGGARAN', values='count', title='Record Punishment Current Month', color_discrete_sequence=WARNA_PIE)
        fig_curr.update_traces(textinfo='percent+label+value', textposition='outside')
        fig_curr.update_layout(showlegend=False)
        st.plotly_chart(fig_curr, use_container_width=True)

d_day = df_chart.groupby('TANGGAL_HARI').size().reset_index(name='count')
d_day = d_day.sort_values('TANGGAL_HARI')
d_day = d_day.set_index('TANGGAL_HARI').reindex(range(1, 32), fill_value=0).reset_index()
d_day.columns = ['TANGGAL_HARI', 'count']
fig_day = px.line(d_day, x='TANGGAL_HARI', y='count', title='Record Punishment Day to Day', markers=True, text='count', color_discrete_sequence=[WARNA])
fig_day.update_traces(textposition='top center', line=dict(width=3))
fig_day.update_layout(showlegend=False, plot_bgcolor='white', xaxis=dict(tickmode='linear', tick0=1, dtick=1, range=[1, 31], title='Tanggal'), yaxis=dict(title='Total'))
st.plotly_chart(fig_day, use_container_width=True)

st.write("### 📋 Detail Analisis")
col_a, col_b = st.columns(2)
with col_a:
    d2 = df_f['JENIS PELANGGARAN'].value_counts().reset_index()
    d2.columns = ['JENIS PELANGGARAN', 'count']
    fig2 = px.pie(d2, names='JENIS PELANGGARAN', values='count', title='Pelanggaran per Jenis (REGULER vs SISTEM)', color_discrete_sequence=WARNA_PIE)
    fig2.update_traces(textinfo='percent+label+value', textposition='outside')
    fig2.update_layout(showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    top_op = df_f['OPERATING POINT'].value_counts().head(10).reset_index()
    top_op.columns = ['OPERATING POINT', 'count']
    fig3 = px.bar(top_op, x='count', y='OPERATING POINT', orientation='h', title='Top 10 Operating Point Terbanyak Pelanggaran', text='count', color_discrete_sequence=[WARNA])
    fig3.update_traces(textposition='outside')
    fig3.update_layout(showlegend=False, plot_bgcolor='white')
    st.plotly_chart(fig3, use_container_width=True)

st.write("### Detail Data Pelanggaran")
df_tampil = df_f.drop(columns=['TANGGAL_SORT', 'ID_KARYAWAN'], errors='ignore')
st.dataframe(df_tampil, use_container_width=True)

st.write("### Karyawan Paling Sering Melanggar")
top_nama = df_f.groupby(['NAMA','OPERATING POINT']).size().reset_index(name='JUMLAH').sort_values('JUMLAH', ascending=False).head(10)
st.dataframe(top_nama, use_container_width=True)
