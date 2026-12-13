import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MaPlant",
    page_icon="🌿",
    layout="wide",
)

# --- KOYU TEMA + YEŞİL ÇİZGİLER VE VURGULAR ---
st.markdown(
    """
    <style>
        .maplant-box {
            background-color: #13221A;
            border: 1.5px solid #2D6A4F;
            border-left: 6px solid #74C69D;
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 12px;
        }
        .maplant-card {
            background-color: #141C18;
            border: 1px solid #2D6A4F;
            border-top: 3px solid #74C69D;
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 14px;
        }
        .maplant-line {
            border: none;
            height: 2px;
            background: linear-gradient(90deg, #74C69D 0%, #2D6A4F 65%, transparent 100%);
            margin: 14px 0;
        }
        .zone-badge {
            display: inline-block;
            padding: 5px 12px;
            border-radius: 8px;
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.85rem;
            margin: 0 8px 8px 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- GENELLEŞTİRİLMİŞ ŞEHİR / BÖLGE SINIRLARI (Kesin konum değildir) ---
CITY_ZONES = {
    "Sinop": {
        "coords": [[42.12, 34.45], [42.14, 35.45], [41.55, 35.55], [41.48, 34.45]],
        "TR": "Sinop (Genel İl Sınırı)",
        "EN": "Sinop (General Province)",
    },
    "Trabzon": {
        "coords": [[41.15, 39.20], [41.12, 40.35], [40.68, 40.35], [40.70, 39.20]],
        "TR": "Trabzon (Genel İl Sınırı)",
        "EN": "Trabzon (General Province)",
    },
    "Trabzon-Maçka": {
        "coords": [[40.92, 39.38], [40.92, 39.82], [40.62, 39.82], [40.62, 39.38]],
        "TR": "Trabzon / Maçka (Genel Bölge)",
        "EN": "Trabzon / Maçka (General Zone)",
    },
    "Artvin": {
        "coords": [[41.58, 41.25], [41.55, 42.45], [40.85, 42.45], [40.88, 41.25]],
        "TR": "Artvin (Genel İl Sınırı)",
        "EN": "Artvin (General Province)",
    },
    "Samsun": {
        "coords": [[41.72, 35.40], [41.68, 37.15], [40.95, 37.15], [40.98, 35.40]],
        "TR": "Samsun (Genel İl Sınırı)",
        "EN": "Samsun (General Province)",
    },
    "Bolu": {
        "coords": [[41.05, 30.85], [41.05, 32.45], [40.35, 32.45], [40.35, 30.85]],
        "TR": "Bolu (Genel İl Sınırı)",
        "EN": "Bolu (General Province)",
    },
    "Batı Karadeniz": {
        "coords": [[42.00, 30.85], [42.05, 34.45], [40.35, 34.45], [40.35, 30.85]],
        "TR": "Batı Karadeniz (Genel Bölge)",
        "EN": "Western Black Sea (General Zone)",
    },
    "Karadeniz Genel": {
        "coords": [[42.10, 31.00], [42.05, 42.30], [40.55, 42.30], [40.60, 31.00]],
        "TR": "Karadeniz Kuşağı (Genel Bölge)",
        "EN": "Black Sea Belt (General Zone)",
    },
}

PILOT_SPECIES = [
    {"tr": "Güzelavrat Otu", "en": "Deadly Nightshade", "sci": "Atropa belladonna", "regions": ["Sinop", "Trabzon", "Artvin"]},
    {"tr": "Çöpleme", "en": "Black Hellebore", "sci": "Helleborus orientalis", "regions": ["Samsun", "Trabzon", "Bolu"]},
    {"tr": "Erkek Eğrelti Otu", "en": "Male Fern", "sci": "Dryopteris filix-mas", "regions": ["Batı Karadeniz"]},
    {"tr": "Yüksük Otu", "en": "Rusty Foxglove", "sci": "Digitalis ferruginea", "regions": ["Trabzon", "Trabzon-Maçka"]},
    {"tr": "Tatula", "en": "Jimsonweed", "sci": "Datura stramonium", "regions": ["Trabzon-Maçka"]},
    {"tr": "Banotu", "en": "Black Henbane", "sci": "Hyoscyamus niger", "regions": ["Trabzon-Maçka"]},
    {"tr": "İtüzümü", "en": "Black Nightshade", "sci": "Solanum nigrum", "regions": ["Trabzon-Maçka"]},
    {"tr": "Yaban Yasemini / Sofur", "en": "Bittersweet Nightshade", "sci": "Solanum dulcamara", "regions": ["Trabzon-Maçka"]},
    {"tr": "Deniz Üzümü / Şeytançamı", "en": "Ephedra", "sci": "Ephedra major", "regions": ["Karadeniz Genel"]},
    {"tr": "Kara Ardıç", "en": "Savin Juniper", "sci": "Juniperus sabina", "regions": ["Batı Karadeniz"]},
]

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
        "map_heading": "Şehir Sınırları Renkli Kapsam Haritası",
        "map_info": "Kesin nokta konum paylaşılmaz; seçili türün bulunduğu şehir/bölge sınırları seçilen renkle (varsayılan turuncu) kaplanır.",
        "pick_species": "Tür seçin",
        "pick_color": "Bölge rengi",
        "colors": {"Turuncu": "#F97316", "Yeşil": "#2D6A4F", "Mavi": "#0284C7", "Mor": "#7C3AED"},
        "shaded_zones": "Haritada Boyanan Şehir / Bölgeler:",
        "next_step": "2. adım tamam: Koyu tema, yeşil çizgiler ve renkli şehir sınırları haritası hazır. Bir sonraki adımda Bitki Kataloğu ve gerçek görselleri ekleyeceğiz.",
    },
    "EN": {
        "title": "🌿 MaPlant",
        "subtitle": "Black Sea Toxic Flora Coverage, Scientific Blind Spots, and Safety Guide",
        "alert": "If poisoning is suspected, contact **114 UZEM** (Türkiye) or **112** immediately without waiting for symptoms.",
        "tabs": ["🗺️ Map & Regions", "🌿 Plant Catalog", "📊 Blind Spot Analysis", "🚨 Safety Guide"],
        "map_heading": "City-Boundary Colored Coverage Map",
        "map_info": "Exact coordinates are never shared; city/region boundaries where the selected species occurs are shaded with the chosen color (orange by default).",
        "pick_species": "Select a species",
        "pick_color": "Zone fill color",
        "colors": {"Orange": "#F97316", "Green": "#2D6A4F", "Blue": "#0284C7", "Purple": "#7C3AED"},
        "shaded_zones": "Shaded Cities / Regions on Map:",
        "next_step": "Step 2 complete: Dark theme, green dividers, and colored city-boundary map are ready. Next step will add the Plant Catalog and verified botanical images.",
    },
}

t = TEXT[lang]
lkey = lang.lower()

st.markdown(
    f"""
    <div class="maplant-box">
        <h1 style="margin:0; color:#D8F3DC;">{t["title"]}</h1>
        <p style="margin:6px 0 0 0; color:#95D5B2; font-weight:500;">{t["subtitle"]}</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.warning(t["alert"])
st.markdown('<hr class="maplant-line"/>', unsafe_allow_html=True)


def build_map_html(regions: list[str], fill_color: str, lang_code: str) -> str:
    items = []
    for r in regions:
        zone = CITY_ZONES.get(r)
        if zone:
            items.append(f'{{name: "{zone[lang_code]}", coords: {zone["coords"]}}}')
    arr_js = "[" + ", ".join(items) + "]"
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8"/>
      <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
      <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
      <style>
        html, body, #map {{ margin: 0; padding: 0; width: 100%; height: 350px; border-radius: 10px; }}
      </style>
    </head>
    <body>
      <div id="map"></div>
      <script>
        var map = L.map('map').setView([41.3, 36.2], 6);
        L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
          attribution: '&copy; OpenStreetMap contributors',
          maxZoom: 18
        }}).addTo(map);

        var zones = {arr_js};
        var layers = [];
        zones.forEach(function(z) {{
          var poly = L.polygon(z.coords, {{
            color: '{fill_color}',
            weight: 2.5,
            fillColor: '{fill_color}',
            fillOpacity: 0.45
          }}).addTo(map);
          poly.bindPopup('<b>' + z.name + '</b>');
          layers.push(poly);
        }});
        if (layers.length > 0) {{
          map.fitBounds(L.featureGroup(layers).getBounds().pad(0.25));
        }}
      </script>
    </body>
    </html>
    """


tab1, tab2, tab3, tab4 = st.tabs(t["tabs"])

with tab1:
    st.subheader(t["map_heading"])
    st.info(t["map_info"])

    left_col, right_col = st.columns([1.2, 1.8], gap="large")
    with left_col:
        st.markdown('<div class="maplant-card">', unsafe_allow_html=True)
        color_label = st.selectbox(t["pick_color"], list(t["colors"].keys()), index=0)
        fill_hex = t["colors"][color_label]

        labels = [f"{s[lkey]} ({s['sci']})" for s in PILOT_SPECIES]
        selected_label = st.radio(t["pick_species"], labels)
        selected_species = PILOT_SPECIES[labels.index(selected_label)]
        st.markdown("</div>", unsafe_allow_html=True)

    with right_col:
        st.markdown('<div class="maplant-card">', unsafe_allow_html=True)
        st.markdown(f"### {selected_species[lkey]} — *{selected_species['sci']}*")
        st.markdown(f"**{t['shaded_zones']}**", unsafe_allow_html=True)

        badges = ""
        for r in selected_species["regions"]:
            zname = CITY_ZONES.get(r, {}).get(lang, r)
            badges += f'<span class="zone-badge" style="background-color:{fill_hex};">{zname}</span>'
        st.markdown(badges, unsafe_allow_html=True)

        components.html(build_map_html(selected_species["regions"], fill_hex, lang), height=360)
        st.markdown("</div>", unsafe_allow_html=True)

for tab in (tab2, tab3, tab4):
    with tab:
