import streamlit as st

st.set_page_config(
    page_title="MaPlant",
    page_icon="🌿",
    layout="wide",
)

# Krem zemin + orman yeşili çizgiler ve vurgular (metin renklerini bozmadan)
st.markdown(
    """
    <style>
        .stApp {
            background-color: #F6F1E7;
        }
        .maplant-box {
            background-color: #FCFBF7;
            border: 1.5px solid #2D6A4F;
            border-left: 6px solid #1B4332;
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 12px;
        }
        .maplant-line {
            border: none;
            height: 2px;
            background-color: #52796F;
            margin: 14px 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Dil seçimi
_, lang_col = st.columns([6, 1])
with lang_col:
    lang = st.selectbox("Dil / Lang", ["TR", "EN"], index=0)

TEXT = {
    "TR": {
        "title": "🌿 MaPlant",
        "subtitle": "Karadeniz Zehirli Flora Kapsamı, Bilimsel Veri Boşlukları (Blind Spot) ve Güvenlik Rehberi",
        "alert": "Zehirlenme şüphesinde belirti beklemeden **114 UZEM** veya acil durumlarda **112** ile iletişime geçin.",
        "tabs": ["🗺️ Harita & Bölge", "🌿 Bitki Kataloğu", "📊 Blind Spot Analizi", "🚨 Güvenlik Rehberi"],
        "step_note": "1. adım hazır: İskelet, dil seçimi ve 4 sekme aktif. Bir sonraki adımda harita ve şehir sınırlarını ekleyeceğiz.",
    },
    "EN": {
        "title": "🌿 MaPlant",
        "subtitle": "Black Sea Toxic Flora Coverage, Scientific Blind Spots, and Safety Guide",
        "alert": "If poisoning is suspected, contact **114 UZEM** (Türkiye) or **112** immediately without waiting for symptoms.",
        "tabs": ["🗺️ Map & Regions", "🌿 Plant Catalog", "📊 Blind Spot Analysis", "🚨 Safety Guide"],
        "step_note": "Step 1 ready: Layout, language toggle, and 4 tabs are active. Next step will add the colored city-boundary map.",
    },
}

t = TEXT[lang]

st.markdown(
    f"""
    <div class="maplant-box">
        <h1 style="margin:0; color:#1B4332;">{t["title"]}</h1>
        <p style="margin:6px 0 0 0; color:#2D6A4F; font-weight:500;">{t["subtitle"]}</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.warning(t["alert"])
st.markdown('<hr class="maplant-line"/>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(t["tabs"])
for tab in (tab1, tab2, tab3, tab4):
    with tab:
        st.info(t["step_note"])
