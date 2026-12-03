import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Monitoring Operation SETRA", layout="wide")

# --- DESIGN ELEGAN ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #F4F5F7; }
    .block-container { padding-top: 1.2rem; max-width: 1350px; }

    /* HEADER ELEGAN */
    .topbar {
        background: #FFFFFF;
        border: 1px solid #E8E9EC;
        border-radius: 16px;
        padding: 18px 24px;
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 18px;
    }
    .topbar h1 { margin:0; font-size: 22px; font-weight: 700; color: #111827; letter-spacing: -0.5px; }
    .topbar p { margin: 4px 0 0 0; font-size: 13px; color: #6B7280; }
    .badge {
        background: #FEF3C7; color: #92400E; font-size: 11px; font-weight: 600;
        padding: 6px 12px; border-radius: 20px; letter-spacing: 0.5px;
    }

    /* KPI ELEGAN */
    div[data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #E8E9EC !important;
        border-radius: 14px !important;
        padding: 18px 18px 14px 18px !important;
        box-shadow: none !important;
    }
    div[data-testid="stMetric"] label {
        color: #6B7280 !important; font-size: 12px !important;
        font-weight: 600 !important; text-transform: uppercase; letter-spacing: 0.5px;
    }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #111827 !important; font-size: 30px !important; font-weight: 700 !important;
    }

    /* SECTION TITLE */
    .section-title {
        font-size: 15px; font-weight: 700; color: #111827;
        margin: 22px 0 12px 0; display: flex; align-items: center; gap: 8px;
    }
    .section-title::before {
        content: ""; width: 6px; height: 18px; background: #C9A86A;
        border-radius: 3px; display: inline-block;
    }

    /* CHART BOX */
    div[data-testid="stPlotlyChart"] {
        background: white; border: 1px solid #E8E9EC;
        border-radius: 14px; padding: 8px;
    }
    /* TABEL */
    div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; border: 1px solid #E8E9EC; }

    /* SIDEBAR ELEGAN */
    section[data-testid="stSidebar"] { background-color: #111827 !important; border-right: 1px solid #1F2937; }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3, section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p { color: #E5E7EB !important; }
    div[data-testid="stSuccess"] { background: #ECFDF5; color: #065F46; border: 1px solid #A7F3D0; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
c1, c2 = st.columns([1, 5])
with c1:
    st.image("LOGO.png", width=170)
with c2:
    st.markdown("""
    <div class="topbar">
        <div>
            <h1>PT SETRA PRABA PERKASA</h1>
            <p>Dashboard Monitoring Punishment &nbsp;•&nbsp; Operation Division</p>
        </div>
        <div class="badge">● LIVE DATA &nbsp;•&nbsp; GOOGLE SHEETS</div>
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
    bulan_map = {'Januari':'January','Februari':'February','Maret':'March','April':'April','Mei':'May','Juni':'June','Juli':'July','Agustus':'August','September':'September','Oktober':'October','November':'November','Desember':'December'}
    df['TANGGAL'] = df['TANGGAL'].astype(str)
    for indo, eng in bulan_map.items():
        df['TANGGAL'] = df['TANGGAL'].str.replace(indo, eng, regex=False)
    df['TANGGAL_SORT'] = pd.to_datetime(df['TANGGAL'], errors='coerce')
    df = df.sort_values('TANGGAL_SORT', ascending=False)
    df['NAMA'] = df['NAMA'].astype(str).str.strip().str.upper()
    df['NIK'] = df['NIK'].astype(str).str.strip()
    df['ID_KARYAWAN'] = df.apply(lambda x: x['NIK'] if x['NIK'] not in ['nan','','None'] else x['NAMA'], axis=1)
    return df

try:
    df = load_data()
except:
    st.error("Gagal ambil data dari Google Sheets.")
    st.stop()

st.success(f"Data berhasil diambil — Total {len(df)} pelanggaran dari Google Sheets.")

st.sidebar.header("Filter Data")
tahun_pilih = st.sidebar.multiselect("Tahun", sorted(df['TAHUN'].dropna().unique()), default=sorted(df['TAHUN'].dropna().unique()))
bulan_pilih = st.sidebar.multiselect("Bulan", sorted(df['BULAN'].dropna().unique()), default=sorted(df['BULAN'].dropna().unique()))
jenispelanggaran_pilih = st.sidebar.multiselect("Jenis Pelanggaran", sorted(df['JENIS PELANGGARAN'].dropna().unique()), default=sorted(df['JENIS PELANGGARAN'].dropna().unique()))
vendor_pilih = st.sidebar.multiselect("Vendor", sorted(df['VENDOR'].dropna().unique()), default=sorted(df['VENDOR'].dropna().unique()))

df_f = df[(df['TAHUN'].isin(tahun_pilih)) & (df['BULAN'].isin(bulan_pilih)) & (df['VENDOR'].isin(vendor_pilih)) & (df["JENIS PELANGGARAN"].isin(jenispelanggaran_pilih))]

def hitung_jenis(keyword):
    return len(df_f[df_f['JENIS PELANGGARAN'].astype(str).str.contains(keyword, case=False, na=False)])

st.markdown('<div class="section-title">Ringkasan Pelanggaran</div>', unsafe_allow_html=True)
k1, k2, k3 = st.columns(3)
k1.metric("Total Pelanggaran", len(df_f))
k2.metric("Total Karyawan Terlibat", df_f['ID_KARYAWAN'].nunique())
k3.metric("Rasio BBM", hitung_jenis("RASIO BBM"))
k4, k5, k6 = st.columns(3)
k4.metric("GPS", hitung_jenis("GPS"))
k5.metric("System", hitung_jenis("SYSTEM"))
k6.metric("Reguler", hitung_jenis("REGULER"))

# --- PALET ELEGAN ---
NAVY = "#1F2A44"
EMAS = "#C9A86A"
SLATE = "#64748B"
PIE_COLORS = ["#1F2A44", "#C9A86A", "#94A3B8", "#64748B", "#E2E8F0", "#334155"]

st.markdown('<div class="section-title">Record Punishment</div>', unsafe_allow_html=True)
df_chart = df_f.dropna(subset=['TANGGAL_SORT']).copy()
df_chart['BULAN_ANGKA'] = df_chart['TANGGAL_SORT'].dt.month
df_chart['TANGGAL_HARI'] = df_chart['TANGGAL_SORT'].dt.day

col_new1, col_new2 = st.columns(2)
with col_new1:
    d_ytd = df_chart.groupby('BULAN_ANGKA').size().reset_index(name='count').sort_values('BULAN_ANGKA')
    fig_ytd = px.bar(d_ytd, x='BULAN_ANGKA', y='count', title='Trend Record Punishment YTD', color_discrete_sequence=[NAVY], text='count')
    fig_ytd.update_traces(textposition='outside', textfont=dict(color="#111827", size=11))
    fig_ytd.update_layout(showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter", color="#111827"), title_font=dict(size=14, color="#111827"), xaxis=dict(title="", showgrid=False), yaxis=dict(title="", showgrid=True, gridcolor="#F1F5F9"))
    st.plotly_chart(fig_ytd, use_container_width=True)

with col_new2:
    if len(df_chart) > 0:
        bulan_terakhir = df_chart['BULAN_ANGKA'].max()
        df_curr = df_chart[df_chart['BULAN_ANGKA'] == bulan_terakhir]
        d_curr = df_curr['JENIS PELANGGARAN'].value_counts().reset_index()
        d_curr.columns = ['JENIS PELANGGARAN', 'count']
        fig_curr = px.pie(d_curr, names='JENIS PELANGGARAN', values='count', title='Record Punishment Current Month', color_discrete_sequence=PIE_COLORS, hole=0.45)
        fig_curr.update_traces(textinfo='percent+label+value', textposition='outside', textfont=dict(size=11))
        fig_curr.update_layout(showlegend=False, font=dict(family="Inter"))
        st.plotly_chart(fig_curr, use_container_width=True)

d_day = df_chart.groupby('TANGGAL_HARI').size().reset_index(name='count').sort_values('TANGGAL_HARI')
d_day = d_day.set_index('TANGGAL_HARI').reindex(range(1, 32), fill_value=0).reset_index()
d_day.columns = ['TANGGAL_HARI', 'count']
fig_day = px.line(d_day, x='TANGGAL_HARI', y='count', title='Record Punishment Day to Day', markers=True, text='count', color_discrete_sequence=[NAVY])
fig_day.update_traces(textposition='top center', line=dict(width=2), marker=dict(size=6, color=EMAS, line=dict(color=NAVY, width=1)))
fig_day.update_layout(showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter"), title_font=dict(size=14), xaxis=dict(tickmode='linear', tick0=1, dtick=1, range=[1,31], title="Tanggal", showgrid=False), yaxis=dict(title="Total", showgrid=True, gridcolor="#F1F5F9"))
st.plotly_chart(fig_day, use_container_width=True)

st.markdown('<div class="section-title">Detail Analisis</div>', unsafe_allow_html=True)
col_a, col_b = st.columns(2)
with col_a:
    d2 = df_f['JENIS PELANGGARAN'].value_counts().reset_index()
    d2.columns = ['JENIS PELANGGARAN', 'count']
    fig2 = px.pie(d2, names='JENIS PELANGGARAN', values='count', title='Pelanggaran per Jenis', color_discrete_sequence=PIE_COLORS, hole=0.45)
    fig2.update_traces(textinfo='percent+label+value', textposition='outside')
    fig2.update_layout(showlegend=False, font=dict(family="Inter"))
    st.plotly_chart(fig2, use_container_width=True)
with col_b:
    top_op = df_f['OPERATING POINT'].value_counts().head(10).reset_index()
    top_op.columns = ['OPERATING POINT', 'count']
    fig3 = px.bar(top_op, x='count', y='OPERATING POINT', orientation='h', title='Top 10 Operating Point', text='count', color_discrete_sequence=[NAVY])
    fig3.update_traces(textposition='outside')
    fig3.update_layout(showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter"), title_font=dict(size=14), xaxis=dict(showgrid=True, gridcolor="#F1F5F9"), yaxis=dict(showgrid=False))
    st.plotly_chart(fig3, use_container_width=True)

st.markdown('<div class="section-title">Detail Data Pelanggaran</div>', unsafe_allow_html=True)
df_tampil = df_f.drop(columns=['TANGGAL_SORT', 'ID_KARYAWAN'], errors='ignore')
st.dataframe(df_tampil, use_container_width=True)

st.markdown('<div class="section-title">Karyawan Paling Sering Melanggar</div>', unsafe_allow_html=True)
top_nama = df_f.groupby(['NAMA','OPERATING POINT']).size().reset_index(name='JUMLAH').sort_values('JUMLAH', ascending=False).head(10)
st.dataframe(top_nama, use_container_width=True)
