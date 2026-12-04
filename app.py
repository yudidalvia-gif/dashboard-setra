import streamlit as st

st.set_page_config(page_title="SETRA - Dashboard Monitoring", layout="wide")

st.markdown("""
<style>
    .block-container { max-width: 1000px; padding-top: 2rem; }
    div[data-testid="stButton"] > button {
        width: 100%; height: 55px; border-radius: 10px;
        border: 1px solid #D6E0F0; background: white;
        color: #5B6B85; font-weight: 600; font-size: 12px;
        letter-spacing: 0.5px;
    }
    div[data-testid="stButton"] > button:hover {
        border-color: #0E4DA4; color: #0E4DA4;
        box-shadow: 0 4px 15px rgba(14,77,164,0.15);
    }
</style>
""", unsafe_allow_html=True)

st.image("LOGO.png", width=320)
st.markdown("<h2 style='text-align:center; color:#071F45;'>PT SETRA PRABA PERKASA</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#5B6B85;'>Dashboard Monitoring - Operation Division - Live Data Google Sheets</p>", unsafe_allow_html=True)

st.markdown("### Pilih Dashboard")

# BARIS 1 - No.1 dan No.2
col1, col2 = st.columns(2)
with col1:
    if st.button("DASHBOARD PUNISHMENT"):
        st.switch_page("pages/1_Punishment.py")
with col2:
    if st.button("GPS ANALYTICS"):
        st.switch_page("pages/6_GPS_Analytics.py")

# BARIS 2 - No.3 dan No.4
col3, col4 = st.columns(2)
with col3:
    if st.button("DASHBOARD RASIO BBM"):
        st.switch_page("pages/2_Rasio_BBM.py")
with col4:
    if st.button("DASHBOARD KPI"):
        st.switch_page("pages/3_KPI.py")

# BARIS 3 - No.5 dan No.6
col5, col6 = st.columns(2)
with col5:
    if st.button("DASHBOARD MONITORING DAILY"):
        st.switch_page("pages/4_Monitoring_Daily.py")
with col6:
    if st.button("DASHBOARD SAFETY ACTIVITY"):
        st.switch_page("pages/5_Safety_Activity.py")
