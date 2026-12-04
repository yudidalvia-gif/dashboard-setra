import streamlit as st

st.set_page_config(page_title="SETRA - Dashboard Monitoring", layout="centered")

st.markdown("""
<style>
    .block-container { max-width: 750px; padding-top: 3rem; }
    /* Bikin semua tombol sama besar & rata */
    div[data-testid="stButton"] > button {
        width: 100% !important;
        height: 52px !important;
        border-radius: 10px !important;
        border: 1px solid #E0E0E0 !important;
        background-color: #F2F4F7 !important;
        color: #6B7280 !important;
        font-weight: 600 !important;
        font-size: 12px !important;
        letter-spacing: 0.5px !important;
        white-space: nowrap !important;
    }
    div[data-testid="stButton"] > button:hover {
        border-color: #0E4DA4 !important;
        color: #0E4DA4 !important;
        background-color: white !important;
    }
    /* Biar kolom kiri-kanan jaraknya pas */
    div[data-testid="stHorizontalBlock"] {
        gap: 1rem !important;
    }
</style>
""", unsafe_allow_html=True)

# Logo tengah
col_logo1, col_logo2, col_logo3 = st.columns([1, 2, 1])
with col_logo2:
    st.image("LOGO.png", use_container_width=True)

st.markdown("<h2 style='text-align:center; color:#071F45; margin-top:10px;'>PT SETRA PRABA PERKASA</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#6B7280; font-size:14px;'>Dashboard Monitoring - Operation Division - Live Data Google Sheets</p>", unsafe_allow_html=True)

st.markdown("<h3 style='color:#071F45; margin-top:25px;'>Pilih Dashboard</h3>", unsafe_allow_html=True)

# BARIS 1 - No.1 dan No.2
c1, c2 = st.columns(2)
with c1:
    if st.button("DASHBOARD PUNISHMENT"):
        st.switch_page("pages/1_Punishment.py")
with c2:
    if st.button("GPS ANALYTICS"):
        st.switch_page("pages/6_GPS_Analytics.py")

# BARIS 2 - No.3 dan No.4
c3, c4 = st.columns(2)
with c3:
    if st.button("DASHBOARD RASIO BBM"):
        st.switch_page("pages/2_Rasio_BBM.py")
with c4:
    if st.button("DASHBOARD KPI"):
        st.switch_page("pages/3_KPI.py")

# BARIS 3 - No.5 dan No.6
c5, c6 = st.columns(2)
with c5:
    if st.button("DASHBOARD MONITORING DAILY"):
        st.switch_page("pages/4_Monitoring_Daily.py")
with c6:
    if st.button("DASHBOARD SAFETY ACTIVITY"):
        st.switch_page("pages/5_Safety_Activity.py")
