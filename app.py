# ================= MENU AWAL - DESIGN BARU, TETEP WARNA SETRA =================
# CSS khusus menu doang, design dashboard di bawah TIDAK diubah
st.markdown("""
<style>
    div[data-testid="stButton"] > button {
        background: white !important;
        border: 1px solid #D6E0F0 !important;
        border-radius: 16px !important;
        padding: 28px 18px !important;
        box-shadow: 0 4px 18px rgba(7,31,69,0.07) !important;
        text-align: center !important;
        transition: 0.2s;
        height: 150px !important;
    }
    div[data-testid="stButton"] > button:hover {
        border: 2px solid #0E4DA4 !important;
        box-shadow: 0 10px 28px rgba(14,77,164,0.20) !important;
        transform: translateY(-2px);
    }
    div[data-testid="stButton"] > button > div > p {
        font-size: 16px !important;
        font-weight: 800 !important;
        color: #071F45 !important;
        line-height: 1.4 !important;
        white-space: pre-line !important;
    }
    .menu-sub {
        text-align: center; color: #5B6B85; font-size: 13px; margin-top: -8px; margin-bottom: 18px;
    }
</style>
""", unsafe_allow_html=True)

if st.session_state.menu == "home":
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
    st.markdown('<p style="text-align:center; color:#8A9AB5; font-size:12px;">PT SETRA PRABA PERKASA • Operation Division • Live Data Google Sheets</p>', unsafe_allow_html=True)
    st.stop()
