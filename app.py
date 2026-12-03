# ================= TOMBOL KEMBALI - RAMPING =================
st.markdown("""
<style>
    /* Bikin tombol kembali jadi ramping, nggak ikut gede kayak kartu menu */
    div[data-testid="stButton"] > button {
        height: auto !important;
        padding: 8px 16px !important;
    }
    div[data-testid="stButton"] > button > div > p {
        font-size: 13px !important;
        font-weight: 600 !important;
    }
</style>
""", unsafe_allow_html=True)

if st.button("⬅️ Kembali ke Menu Utama"):
    st.session_state.menu = "home"
    st.rerun()
