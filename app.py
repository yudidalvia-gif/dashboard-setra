import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Dashboard Monitoring Operation SETRA", layout="wide")

# ================= DESIGN DARI WARNA LOGO SETRA =================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #EDF1F8; }
    .block-container { padding-top: 1.2rem; max-width: 1350px; }
    .topbar {
        background: linear-gradient(90deg, #071F45 0%, #0E4DA4 55%, #2A7FFF 100%);
        border-radius: 16px; padding: 20px 26px;
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 18px; box-shadow: 0 8px 25px rgba(7,31,69,0.25);
    }
    .topbar h1 { margin:0; font-size: 23px; font-weight: 800; color: white; letter-spacing: -0.5px; }
    .topbar p { margin: 4px 0 0 0; font-size: 13px; color: #D6E4FF; }
    .badge {
        background: rgba(255,255,255,0.18); color: white; font-size: 11px; font-weight: 600;
        padding: 7px 13px; border-radius: 20px; letter-spacing: 0.5px;
        border: 1px solid rgba(255,255,255,0.3);
    }
    div[data-testid="stMetric"] {
        background: #FFFFFF !important; border: 1px solid #D6E0F0 !important;
        border-top: 4px solid #0E4DA4 !important; border-radius: 14px !important;
        padding: 18px !important; box-shadow: 0 2px 10px rgba(7,31,69,0.06) !important;
    }
    div[data-testid="stMetric"] label {
        color: #5B6B85 !important; font-size: 11px !important;
        font-weight: 700 !important; text-transform: uppercase; letter-spacing: 0.7px;
    }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #071F45 !important; font-size: 30px !important; font-weight: 800 !important;
    }
    .section-title {
        font-size: 15px; font-weight: 800; color: #071F45;
        margin: 22px 0 12px 0; display: flex; align-items: center; gap: 9px;
    }
    .section-title::before {
        content: ""; width: 6px; height: 20px;
        background: linear-gradient(180deg, #0E4DA4, #2A7FFF);
        border-radius: 3px; display: inline-block;
    }
    div[data-testid="stPlotlyChart"] {
        background: white; border: 1px solid #D6E0F0;
        border-radius: 14px; padding: 8px;
        box-shadow: 0 2px 10px rgba(7,31,69,0.05);
    }
    div[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; border: 1px solid #D6E0F0; }
    section[data-testid="stSidebar"] { background: linear-gradient(180deg, #071F45 0%, #0A2E62 100%) !important; }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3, section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p { color: #E6EEFF !important; }
    div[data-testid="stSuccess"] { background: #E8F0FF; color: #071F45; border: 1px solid #B9CFFF; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

if "menu" not in st.session_state:
    st.session_state.menu = "home"

# ================= HEADER =================
if st.session_state.menu == "home":
    st.markdown("""
    <style>
        .logo-box { background: white; border: 1px solid #D6E0F0; border-radius: 18px; padding: 22px 20px 16px 20px; text-align: center; box-shadow: 0 8px 25px rgba(7,31,69,0.08); margin-bottom: 18px; }
        .logo-box h1 { margin: 10px 0 0 0; font-size: 26px; font-weight: 800; color: #071F45; letter-spacing: -0.5px; }
        .logo-box p { margin: 4px 0 0 0; font-size: 13px; color: #5B6B85; }
    </style>
    """, unsafe_allow_html=True)
    _, clog, _ = st.columns([1, 1.2, 1])
    with clog:
        st.image("LOGO.png", use_container_width=True)
    st.markdown("""
    <div class="logo-box">
        <h1>PT SETRA PRABA PERKASA</h1>
        <p>Dashboard Monitoring &nbsp;•&nbsp; Operation Division &nbsp;•&nbsp; Live Data Google Sheets</p>
    </div>
    """, unsafe_allow_html=True)
else:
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

# ================= MENU AWAL - 5 KARTU =================
if st.session_state.menu == "home":
    st.markdown("""
    <style>
        div[data-testid="stButton"] > button { background: white !important; border: 1px solid #D6E0F0 !important; border-radius: 16px !important; padding: 28px 18px !important; box-shadow: 0 4px 18px rgba(7,31,69,0.07) !important; height: 150px !important; }
        div[data-testid="stButton"] > button:hover { border: 2px solid #0E4DA4 !important; box-shadow: 0 10px 28px rgba(14,77,164,0.20) !important; }
        div[data-testid="stButton"] > button > div > p { font-size: 16px !important; font-weight: 800 !important; color: #071F45 !important; line-height: 1.4 !important; white-space: pre-line !important; }
    </style>
    """, unsafe_allow_html=True)
    st.markdown('<div class="section-title">Pilih Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#5B6B85; font-size:13px; margin-top:-6px;">Klik salah satu kartu di bawah untuk membuka dashboard.</p>', unsafe_allow_html=True)
    st.write("")
    m1, m2 = st.columns(2)
    with m1:
        if st.button("📕\nDASHBOARD PUNISHMENT\n\nPelanggaran • Top Pelanggar • Per OP", use_container_width=True):
            st.session_state.menu = "punishment"
            st.rerun()
    with m2:
        st.button("⛽\nDASHBOARD RASIO BBM\n\nEfisiensi BBM • Per Armada • Per OP", use_container_width=True, disabled=True)
    st.write("")
    m3, m4 = st.columns(2)
    with m3:
        st.button("🎯\nDASHBOARD KPI\n\nTarget • Ranking Karyawan • Ranking OP", use_container_width=True, disabled=True)
    with m4:
        st.button("📅\nDASHBOARD MONITORING DAILY\n\nMonitoring Harian • Aktivitas Operasi", use_container_width=True, disabled=True)
    st.write("")
    st.button("🦺\nDASHBOARD SAFETY ACTIVITY\n\nToolbox Meeting • Inspeksi • Temuan Safety • Training", use_container_width=True, disabled=True)
    st.write("")
    st.markdown('<p style="text-align:center; color:#8A9AB5; font-size:12px;">PT SETRA PRABA PERKASA • Operation Division • Live Data Google Sheets</p>', unsafe_allow_html=True)
    st.stop()

# ================= TOMBOL KEMBALI =================
st.markdown("""
<style>
    div[data-testid="stButton"] > button { height: auto !important; padding: 8px 16px !important; }
    div[data-testid="stButton"] > button > div > p { font-size: 13px !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

if st.button("⬅️ Kembali ke Menu Utama"):
    st.session_state.menu = "home"
    st.rerun()

# ================= LOAD DATA PUNISHMENT =================
SHEET_ID = "1U2pNGXMfffHxeOF3cXS9ba54TTuqf2q61he-qfX0bSo"
URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid=0"

def bersihin_angka(x):
    try:
        if pd.isna(x):
            return ""
        f = float(x)
        if f.is_integer():
            return str(int(f))
        return str(x).strip()
    except:
        return str(x).strip()

@st.cache_data(ttl=60)
def load_data():
    df = pd.read_csv(URL)
    df.columns = [c.strip().upper() for c in df.columns]
    df = df.loc[:, ~df.columns.duplicated()]
    if 'NO' in df.columns:
        df = df.drop(columns=['NO'])
    if 'TAHUN' in df.columns:
        df['TAHUN'] = df['TAHUN'].apply(bersihin_angka)
    if 'BULAN' in df.columns:
        df['BULAN'] = df['BULAN'].apply(bersihin_angka)
    bulan_map = {'Januari':'January','Februari':'February','Maret':'March','April':'April','Mei':'May','Juni':'June','Juli':'July','Agustus':'August','September':'September','Oktober':'October','November':'November','Desember':'December'}
    df['TANGGAL'] = df['TANGGAL'].astype(str)
    for indo, eng in bulan_map.items():
        df['TANGGAL'] = df['TANGGAL'].str.replace(indo, eng, regex=False)
    df['TANGGAL_SORT'] = pd.to_datetime(df['TANGGAL'], errors='coerce')
    df = df.sort_values('TANGGAL_SORT', ascending=False)
    df['NAMA'] = df['NAMA'].astype(str).str.strip().str.upper()
    df['NIK'] = df['NIK'].astype(str).str.strip()
    df['JENIS PELANGGARAN'] = df['JENIS PELANGGARAN'].astype(str).str.strip().str.upper()
    df['OPERATING POINT'] = df['OPERATING POINT'].astype(str).str.strip().str.upper()
    df['VENDOR'] = df['VENDOR'].astype(str).str.strip().str.upper()
    # --- BARU: JABATAN ---
    if 'JABATAN' in df.columns:
        df['JABATAN'] = df['JABATAN'].astype(str).str.strip().str.upper().replace({'NAN':'-', '':'-', 'NONE':'-'})
    else:
        df['JABATAN'] = '-'
    df['ID_KARYAWAN'] = df.apply(lambda x: x['NIK'] if x['NIK'] not in ['nan','','None'] else x['NAMA'], axis=1)
    return df

try:
    df = load_data()
except:
    st.error("Gagal ambil data dari Google Sheets.")
    st.stop()

st.success(f"Data berhasil diambil — Total {len(df)} pelanggaran dari Google Sheets.")

# ================= FILTER DENGAN SEARCH TERPISAH =================
st.sidebar.header("Filter Data")
st.sidebar.caption("🔍 Ketik di kolom Cari, lalu pilih di bawahnya.")

def filter_searchable(label, all_options, key_cari, key_pilih, placeholder_cari):
    cari = st.sidebar.text_input(f"🔍 Cari {label}", key=key_cari, placeholder=placeholder_cari)
    if cari:
        filtered = [o for o in all_options if cari.lower() in str(o).lower()]
        if not filtered:
            st.sidebar.warning(f"Tidak ada {label} yang cocok dengan '{cari}'")
            filtered = []
    else:
        filtered = all_options
    dipilih = st.sidebar.multiselect(label, options=filtered, default=filtered, key=key_pilih, placeholder=f"Pilih {label}...")
    return dipilih

urutan_bulan = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember",
                "January","February","March","April","May","June","July","August","September","October","November","December",
                "1","2","3","4","5","6","7","8","9","10","11","12"]
list_tahun = sorted([x for x in df['TAHUN'].dropna().unique() if x != ""])
list_bulan = [x for x in urutan_bulan if x in df['BULAN'].unique()]
if not list_bulan:
    list_bulan = sorted(df['BULAN'].dropna().unique())
list_jenis = sorted([x for x in df['JENIS PELANGGARAN'].dropna().unique() if x not in ["NAN",""]])
list_vendor = sorted([x for x in df['VENDOR'].dropna().unique() if x not in ["NAN",""]])
list_op = sorted([x for x in df['OPERATING POINT'].dropna().unique() if x not in ["NAN",""]])
list_jabatan = sorted([x for x in df['JABATAN'].dropna().unique() if x not in ["NAN","-",""]])

tahun_pilih = st.sidebar.multiselect("Tahun", list_tahun, default=list_tahun, placeholder="Pilih Tahun...")
bulan_pilih = st.sidebar.multiselect("Bulan", list_bulan, default=list_bulan, placeholder="Pilih Bulan...")
st.sidebar.markdown("---")
jenispelanggaran_pilih = filter_searchable("Jenis Pelanggaran", list_jenis, "cari_jenis", "pilih_jenis", "Ketik: GPS / BBM / REGULER...")
vendor_pilih = filter_searchable("Vendor", list_vendor, "cari_vendor", "pilih_vendor", "Ketik nama vendor...")
op_pilih = filter_searchable("Operating Point", list_op, "cari_op", "pilih_op", "Ketik: CIK / MARUNDA / BULKY...")
# --- BARU: FILTER JABATAN ---
jabatan_pilih = filter_searchable("Jabatan", list_jabatan, "cari_jabatan", "pilih_jabatan", "Ketik: DRIVER / HELPER / ADMIN...")

if st.sidebar.button("🔄 Reset Semua Filter"):
    for k in ["cari_jenis","pilih_jenis","cari_vendor","pilih_vendor","cari_op","pilih_op","cari_jabatan","pilih_jabatan"]:
        if k in st.session_state:
            del st.session_state[k]
    st.rerun()

df_f = df[
    (df['TAHUN'].isin(tahun_pilih)) &
    (df['BULAN'].isin(bulan_pilih)) &
    (df['VENDOR'].isin(vendor_pilih)) &
    (df["JENIS PELANGGARAN"].isin(jenispelanggaran_pilih)) &
    (df['OPERATING POINT'].isin(op_pilih)) &
    (df['JABATAN'].isin(jabatan_pilih))
]

def hitung_jenis(keyword):
    return len(df_f[df_f['JENIS PELANGGARAN'].astype(str).str.contains(keyword, case=False, na=False)])

# ================= KPI =================
st.markdown('<div class="section-title">Ringkasan Pelanggaran</div>', unsafe_allow_html=True)
k1, k2, k3 = st.columns(3)
k1.metric("Total Pelanggaran", len(df_f))
k2.metric("Total Karyawan Terlibat", df_f['ID_KARYAWAN'].nunique())
k3.metric("Total Pelanggaran Jenis Rasio BBM", hitung_jenis("RASIO BBM"))
k4, k5, k6 = st.columns(3)
k4.metric("Total Pelanggaran Jenis GPS", hitung_jenis("GPS"))
k5.metric("Total Pelanggaran Jenis System", hitung_jenis("SISTEM") + hitung_jenis("SYSTEM"))
k6.metric("Total Pelanggaran Jenis Reguler", hitung_jenis("REGULER"))

NAVY = "#071F45"
BIRU_SETRA = "#0E4DA4"
BIRU_TERANG = "#2A7FFF"
PIE_COLORS = ["#071F45", "#0E4DA4", "#2A7FFF", "#7AB0FF", "#B9CFFF", "#5B6B85"]

# ================= CHART ATAS =================
st.markdown('<div class="section-title">Record Punishment</div>', unsafe_allow_html=True)
df_chart = df_f.dropna(subset=['TANGGAL_SORT']).copy()
df_chart['BULAN_ANGKA'] = df_chart['TANGGAL_SORT'].dt.month
df_chart['TANGGAL_HARI'] = df_chart['TANGGAL_SORT'].dt.day

col1, col2 = st.columns(2)
with col1:
    d_ytd = df_chart.groupby('BULAN_ANGKA').size().reset_index(name='count').sort_values('BULAN_ANGKA')
    fig_ytd = px.bar(d_ytd, x='BULAN_ANGKA', y='count', title='Trend Record Punishment YTD', color_discrete_sequence=[BIRU_SETRA], text='count')
    fig_ytd.update_traces(textposition='outside', textfont=dict(color="#071F45", size=11))
    fig_ytd.update_layout(title_x=0.5, title_xanchor='center', showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter", color="#071F45"), title_font=dict(size=14, color="#071F45"), xaxis=dict(title="Bulan", showgrid=False), yaxis=dict(title="Total", showgrid=True, gridcolor="#EDF1F8"))
    st.plotly_chart(fig_ytd, use_container_width=True)
with col2:
    d_pie = df_f['JENIS PELANGGARAN'].value_counts().reset_index()
    d_pie.columns = ['JENIS PELANGGARAN', 'count']
    fig_pie = px.pie(d_pie, names='JENIS PELANGGARAN', values='count', title='Record Punishment per Jenis Pelanggaran', color_discrete_sequence=PIE_COLORS, hole=0.45)
    fig_pie.update_traces(textinfo='percent+label+value', textposition='outside', textfont=dict(size=11))
    fig_pie.update_layout(title_x=0.5, title_xanchor='center', showlegend=False, font=dict(family="Inter"))
    st.plotly_chart(fig_pie, use_container_width=True)

d_day = df_chart.groupby('TANGGAL_HARI').size().reset_index(name='count').sort_values('TANGGAL_HARI')
d_day = d_day.set_index('TANGGAL_HARI').reindex(range(1, 32), fill_value=0).reset_index()
d_day.columns = ['TANGGAL_HARI', 'count']
fig_day = px.line(d_day, x='TANGGAL_HARI', y='count', title='Record Punishment Day to Day', markers=True, text='count', color_discrete_sequence=[BIRU_SETRA])
fig_day.update_traces(textposition='top center', line=dict(width=2.5), marker=dict(size=6, color=BIRU_TERANG, line=dict(color=NAVY, width=1)))
fig_day.update_layout(title_x=0.5, title_xanchor='center', showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter"), title_font=dict(size=14), xaxis=dict(tickmode='linear', tick0=1, dtick=1, range=[1,31], title="Tanggal", showgrid=False), yaxis=dict(title="Total", showgrid=True, gridcolor="#EDF1F8"))
st.plotly_chart(fig_day, use_container_width=True)

st.markdown('<div class="section-title">Detail Analisis</div>', unsafe_allow_html=True)
top_op = df_f['OPERATING POINT'].value_counts().head(10).reset_index()
top_op.columns = ['OPERATING POINT', 'count']
fig3 = px.bar(top_op, x='count', y='OPERATING POINT', orientation='h', title='Top 10 Operating Point Terbanyak Pelanggaran', text='count', color_discrete_sequence=[BIRU_SETRA])
fig3.update_traces(textposition='outside')
fig3.update_layout(title_x=0.5, title_xanchor='center', showlegend=False, plot_bgcolor='white', paper_bgcolor='white', font=dict(family="Inter"), title_font=dict(size=14), xaxis=dict(showgrid=True, gridcolor="#EDF1F8"), yaxis=dict(showgrid=False))
st.plotly_chart(fig3, use_container_width=True)

# ================= 10 OP PALING LAMA TIDAK UPDATE =================
st.markdown('<div class="section-title">🚨 10 Operating Point Paling Lama Tidak Update</div>', unsafe_allow_html=True)
st.markdown('<p style="color:#5B6B85; font-size:13px; margin-top:-6px;">Diurutkan dari yang paling lama tidak ada data pelanggaran baru. Hitung dari tanggal terakhir update di data yang sudah ter-filter.</p>', unsafe_allow_html=True)
df_last = df_f.dropna(subset=['TANGGAL_SORT']).copy()
if len(df_last) > 0:
    hari_ini = pd.Timestamp(date.today())
    last_update = df_last.groupby('OPERATING POINT')['TANGGAL_SORT'].max().reset_index()
    last_update.columns = ['OPERATING POINT', 'TANGGAL TERAKHIR UPDATE']
    last_update['SELISIH HARI'] = (hari_ini - last_update['TANGGAL TERAKHIR UPDATE']).dt.days
    total_per_op = df_f.groupby('OPERATING POINT').size().reset_index(name='TOTAL DATA')
    last_update = last_update.merge(total_per_op, on='OPERATING POINT', how='left')
    last_update = last_update.sort_values('SELISIH HARI', ascending=False).head(10).reset_index(drop=True)
    last_update.index = last_update.index + 1
    last_update.index.name = 'RANK'
    def bikin_keterangan(hari):
        if hari == 0:
            return "✅ Update hari ini"
        elif hari == 1:
            return "1 hari yang lalu"
        elif hari < 7:
            return f"{hari} hari yang lalu"
        elif hari < 30:
            minggu = hari // 7
            sisa = hari % 7
            if sisa == 0:
                return f"{minggu} minggu yang lalu"
            return f"{minggu} minggu {sisa} hari yang lalu"
        elif hari < 365:
            bulan = hari // 30
            sisa = hari % 30
            return f"{bulan} bulan {sisa} hari yang lalu"
        else:
            tahun = hari // 365
            sisa = hari % 365
            bulan = sisa // 30
            return f"{tahun} tahun {bulan} bulan yang lalu"
    last_update['KETERANGAN'] = last_update['SELISIH HARI'].apply(bikin_keterangan)
    last_update['TANGGAL TERAKHIR UPDATE'] = last_update['TANGGAL TERAKHIR UPDATE'].dt.strftime('%d %B %Y')
    st.dataframe(
        last_update[['OPERATING POINT', 'TANGGAL TERAKHIR UPDATE', 'SELISIH HARI', 'KETERANGAN', 'TOTAL DATA']],
        use_container_width=True,
        column_config={
            "OPERATING POINT": st.column_config.TextColumn("OPERATING POINT", width="medium"),
            "TANGGAL TERAKHIR UPDATE": st.column_config.TextColumn("TANGGAL TERAKHIR UPDATE", width="medium"),
            "SELISIH HARI": st.column_config.NumberColumn("SUDAH BERAPA HARI TIDAK UPDATE", format="%d hari"),
            "KETERANGAN": st.column_config.TextColumn("KETERANGAN", width="medium"),
            "TOTAL DATA": st.column_config.NumberColumn("TOTAL DATA", format="%d"),
        }
    )
    paling_lama = last_update.iloc[0]
    st.warning(f"⚠️ Paling lama: **{paling_lama['OPERATING POINT']}** — terakhir update **{paling_lama['TANGGAL TERAKHIR UPDATE']}** ({paling_lama['KETERANGAN']})")
else:
    st.info("Tidak ada data untuk dihitung. Coba reset filter.")

st.markdown('<div class="section-title">Detail Data Pelanggaran</div>', unsafe_allow_html=True)
df_tampil = df_f.drop(columns=['TANGGAL_SORT', 'ID_KARYAWAN'], errors='ignore')
st.dataframe(df_tampil, use_container_width=True)

# ================= BARU: KARYAWAN + JABATAN =================
st.markdown('<div class="section-title">Karyawan Paling Sering Melanggar</div>', unsafe_allow_html=True)
top_nama = df_f.groupby(['NAMA','OPERATING POINT','JABATAN']).size().reset_index(name='JUMLAH').sort_values('JUMLAH', ascending=False).head(10).reset_index(drop=True)
top_nama.index = top_nama.index + 1
top_nama.index.name = 'RANK'
st.dataframe(top_nama, use_container_width=True)
