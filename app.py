import streamlit as st

st.set_page_config(page_title="Dashboard SETRA", layout="wide")

# --- LOGO PERUSAHAAN ---
_, col_logo, _ = st.columns([1, 1.2, 1])
with col_logo:
    st.image("LOGO.png", use_container_width=True)

st.markdown("""
<div style="background:white; border:1px solid #D6E0F0; border-radius:18px; padding:22px; text-align:center; margin-bottom:18px;">
    <h1 style="margin:0; color:#071F45;">PT SETRA PRABA PERKASA</h1>
    <p style="margin:4px 0 0 0; color:#5B6B85;">Dashboard Monitoring • Operation Division • Live Data Google Sheets</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### Pilih Dashboard")
st.markdown("Klik salah satu di sidebar kiri, atau tombol di bawah ini.")

c1, c2 = st.columns(2)
with c1:
    if st.button("📕 DASHBOARD PUNISHMENT", use_container_width=True):
        st.switch_page("pages/1_📕_Punishment.py")
with c2:
    st.button("⛽ DASHBOARD RASIO BBM", use_container_width=True, disabled=True)

c3, c4 = st.columns(2)
with c3:
    st.button("🎯 DASHBOARD KPI", use_container_width=True, disabled=True)
with c4:
    st.button("📅 DASHBOARD MONITORING DAILY", use_container_width=True, disabled=True)

st.button("🦺 DASHBOARD SAFETY ACTIVITY", use_container_width=True, disabled=True)
