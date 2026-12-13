import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MaPlant",
    page_icon="🌿",
    layout="wide",
)

# --- KREM ZEMİN + NET KOYU METİNLER + YEŞİL ARA ÇİZGİLER ---
st.markdown(
    """
    <style>
        .stApp, .main, [data-testid="stAppViewContainer"] {
            background-color: #F6F2E9 !important;
            color: #1B2A22 !important;
        }
        [data-testid="stHeader"] {
            background-color: rgba(246, 242, 233, 0.95) !important;
            border-bottom: 1px solid #C8D8CE !important;
        }
        p, span, label, div, li, h1, h2, h3, h4, .stMarkdown, .stCaption, [data-testid="stWidgetLabel"] p {
            color: #1B2A22 !important;
        }
        .stRadio label span, .stSelectbox label span, .stTextInput label span {
            color: #1B2A22 !important;
        }
        .main-header {
            background: linear-gradient(135deg, #E8F0E8 0%, #DCEAE0 100%);
            border: 1.5px solid #2D6A4F;
            border-left: 6px solid #1B4332;
            border-radius: 14px;
            padding: 18px 24px;
            margin-bottom: 14px;
        }
        .main-title {
            font-size: 2rem;
            font-weight: 800;
            color: #1B4332 !important;
            margin: 0;
            letter-spacing: 0.3px;
        }
        .main-sub {
            color: #2F5241 !important;
            font-size: 0.96rem;
            margin-top: 4px;
        }
        .section-divider {
            border: 0;
            height: 2px;
            background: linear-gradient(90deg, #2D6A4F 0%, #8BB89F 55%, transparent 100%);
            margin: 16px 0;
        }
        .info-card {
            background-color: #FCFBF7;
            border: 1.5px solid #B7CEBF;
            border-top: 3px solid #2D6A4F;
            border-radius: 12px;
            padding: 16px 18px;
            margin-bottom: 16px;
            box-shadow: 0 2px 8px rgba(27, 67, 50, 0.05);
        }
        .tag-pill {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-right: 6px;
            margin-bottom: 6px;
            background-color: #E3F0E8;
            color: #1B4332 !important;
            border: 1px solid #52796F;
        }
        .tag-warn {
            background-color: #FEF3C7;
            color: #78350F !important;
            border: 1px solid #D97706;
        }
        .tag-alert {
            background-color: #FEE2E2;
            color: #7F1D1D !important;
            border: 1px solid #DC2626;
        }
        .city-chip {
            display: inline-block;
            padding: 5px 12px;
            border-radius: 8px;
            font-size: 0.84rem;
            font-weight: 700;
            margin-right: 8px;
            margin-bottom: 8px;
            color: #FFFFFF !important;
            border: 1px solid rgba(27, 67, 50, 0.25);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- GENELLEŞTİRİLMİŞ ŞEHİR / BÖLGE SINIR POLİGONLARI (Kesin konum değildir) ---
CITY_POLYGONS = {
    "Sinop": {
        "coords": [[42.12, 34.45], [42.14, 35.45], [41.55, 35.55], [41.48, 34.45]],
        "tr": "Sinop İli (Genel Sınır)",
        "en": "Sinop Province (General Boundary)",
    },
    "Trabzon": {
        "coords": [[41.15, 39.20], [41.12, 40.35], [40.68, 40.35], [40.70, 39.20]],
        "tr": "Trabzon İli (Genel Sınır)",
        "en": "Trabzon Province (General Boundary)",
    },
    "Trabzon-Maçka": {
        "coords": [[40.92, 39.38], [40.92, 39.82], [40.62, 39.82], [40.62, 39.38]],
        "tr": "Trabzon / Maçka Bölgesi (Genel Sınır)",
        "en": "Trabzon / Maçka Zone (General Boundary)",
    },
    "Artvin": {
        "coords": [[41.58, 41.25], [41.55, 42.45], [40.85, 42.45], [40.88, 41.25]],
        "tr": "Artvin İli (Genel Sınır)",
        "en": "Artvin Province (General Boundary)",
    },
    "Samsun": {
        "coords": [[41.72, 35.40], [41.68, 37.15], [40.95, 37.15], [40.98, 35.40]],
        "tr": "Samsun İli (Genel Sınır)",
        "en": "Samsun Province (General Boundary)",
    },
    "Bolu": {
        "coords": [[41.05, 30.85], [41.05, 32.45], [40.35, 32.45], [40.35, 30.85]],
        "tr": "Bolu İli (Genel Sınır)",
        "en": "Bolu Province (General Boundary)",
    },
    "Batı Karadeniz": {
        "coords": [[42.00, 30.85], [42.05, 34.45], [40.35, 34.45], [40.35, 30.85]],
        "tr": "Batı Karadeniz Kuşağı (Genel Bölge)",
        "en": "Western Black Sea Belt (General Zone)",
    },
    "Karadeniz Genel": {
        "coords": [[42.10, 31.00], [42.05, 42.30], [40.55, 42.30], [40.60, 31.00]],
        "tr": "Karadeniz Kuşağı (Genel Bölge)",
        "en": "Black Sea Belt (General Zone)",
    },
}


def fallback_svg(title: str) -> str:
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 220" style="width:100%;height:175px;border-radius:10px;display:block;">
      <rect width="640" height="220" fill="#E8F0E8"/>
      <rect x="6" y="6" width="628" height="208" rx="8" fill="none" stroke="#2D6A4F" stroke-width="2"/>
      <text x="320" y="102" text-anchor="middle" fill="#1B4332" font-family="Arial, sans-serif" font-size="18" font-weight="bold">{title}</text>
      <text x="320" y="132" text-anchor="middle" fill="#2F5241" font-family="Arial, sans-serif" font-size="13">Botanical Reference Visual</text>
    </svg>
    """


# --- 10 PİLOT TÜR (Gerçek Görsel URL'leri + TR/EN) ---
PLANTS = [
