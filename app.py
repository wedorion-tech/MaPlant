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
    {
        "id": "tb-01",
        "common_name": {"tr": "Güzelavrat Otu", "en": "Deadly Nightshade"},
        "scientific_name": "Atropa belladonna",
        "family": {"tr": "Solanaceae (Patlıcangiller)", "en": "Solanaceae (Nightshade Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen Kayıt", "en": "Supported Record"},
        "tox_verified": True,
        "tox_label": {"tr": "Sağlık Rehberi Eşleşmeli", "en": "Health Guide Aligned"},
        "regions": ["Sinop", "Trabzon", "Artvin"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/4/4e/Atropa_belladonna_%2816628445825%29.jpg",
        "image_credit": "Wikimedia Commons (CC BY-SA 2.0 — Joan Simon)",
        "morphology": {
            "tr": "50–150 cm boylanabilen çok yıllık otsu bitki; çan biçimli morumsu-kahverengi çiçekler ve olgunlaştığında parlak siyah, kiraza benzeyen meyveler taşır.",
            "en": "Perennial herb reaching 50–150 cm with bell-shaped purplish-brown flowers and glossy black cherry-like berries when mature.",
        },
        "distribution_tr": {
            "tr": "Karadeniz nemli orman açıklıkları ve gölgeli yamaçlar (Sinop, Trabzon, Artvin çevresi genelleştirilmiş kayıtları).",
            "en": "Moist Black Sea forest clearings and shaded slopes (generalized records around Sinop, Trabzon, and Artvin).",
        },
        "toxic_compounds": {
            "tr": "Tropan alkaloitleri: atropin, skopolamin, hiyosiyamin.",
            "en": "Tropane alkaloids: atropine, scopolamine, hyoscyamine.",
        },
        "health_risks": {
            "tr": "Antikolinerjik sendrom: göz bebeklerinde büyüme, ağız kuruluğu, çarpıntı, halüsinasyon ve solunum baskılanması riski. Meyveleri yenilebilir meyvelerle karıştırılabilir.",
            "en": "Anticholinergic syndrome: dilated pupils, dry mouth, tachycardia, hallucinations, delirium, and respiratory depression risk. Berries can be mistaken for edible fruit.",
        },
        "blindspots": {
            "tr": ["Karadeniz popülasyonlarına özgü yerel alkaloit yoğunluğu ve vaka istatistiği atfı eksik."],
            "en": ["Local alkaloid concentration and case-statistics citations specific to Black Sea populations are pending."],
        },
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Solanaceae).",
            "OMÜ Veteriner Fakültesi Zehirli Bitkiler Materyali (Sinop, Trabzon, Artvin notları).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi.",
        ],
    },
    {
        "id": "tb-02",
        "common_name": {"tr": "Çöpleme", "en": "Black Hellebore / Lenten Rose"},
        "scientific_name": "Helleborus orientalis",
        "family": {"tr": "Ranunculaceae (Düğünçiçeğigiller)", "en": "Ranunculaceae (Buttercup Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen (1960 Kaydı)", "en": "Supported (1960 Record)"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Samsun", "Trabzon", "Bolu"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/2/26/Helleborus_orientalis_001.JPG",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0 — Meneerke bloem)",
        "morphology": {
            "tr": "Kış sonu–erken ilkbaharda çiçeklenen, derimsi ve elsi parçalı yapraklı çok yıllık bitki; yeşilimsi-beyaz veya pembemsi çiçekler açar.",
            "en": "Late-winter to early-spring flowering perennial with leathery, palmately divided leaves and greenish-white or pinkish blossoms.",
        },
        "distribution_tr": {
            "tr": "Kuzey Anadolu orman altları ve fındıklık kenarları (Samsun, Trabzon ve Bolu çevresi genelleştirilmiş kayıtları).",
            "en": "Northern Anatolian forest understories and hazelnut edges (generalized records around Samsun, Trabzon, and Bolu).",
        },
        "toxic_compounds": {
            "tr": "Kardiyak glikozitler (hellebrin, deglukohellebrin) ve protoanemonin türevleri.",
            "en": "Cardiac glycosides (hellebrin, deglucohellebrin) and protoanemonin derivatives.",
        },
        "health_risks": {
            "tr": "Mide-bağırsak tahrişi, kusma, ishal ve kalp ritim bozuklukları; taze özsuyu ciltte tahriş oluşturabilir.",
            "en": "Gastrointestinal irritation, vomiting, diarrhea, and cardiac rhythm disturbances; fresh sap may irritate skin.",
        },
        "blindspots": {
            "tr": [
                "Coğrafi kayıtların önemli kısmı 1960 tarihli kaynağa dayanmaktadır.",
                "Doğrudan tür-düzeyinde toksikoloji kaynağı eşleştirmesi eksiktir.",
            ],
            "en": [
                "Geographic records rely heavily on a 1960 monograph.",
                "Direct species-level toxicology citation mapping is missing.",
            ],
        },
        "references": [
            "Memleketimizde Yetişen Helleborus'lar (1960).",
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Ranunculaceae).",
        ],
    },
    {
        "id": "tb-03",
        "common_name": {"tr": "Erkek Eğrelti Otu", "en": "Male Fern"},
        "scientific_name": "Dryopteris filix-mas",
        "family": {"tr": "Dryopteridaceae (Eğreltiotugiller)", "en": "Dryopteridaceae (Wood Fern Family)"},
        "taxonomy_status": {"tr": "İnceleme Gerekli", "en": "Review Needed"},
        "geo_verified": False,
        "geo_label": {"tr": "Doğrulama Bekliyor", "en": "Verification Pending"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Batı Karadeniz"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/2/23/Dryopteris_filix-mas_01.jpg",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0 — Kruczy89)",
        "morphology": {
            "tr": "Rozet şeklinde yükselen 50–120 cm uzunluğunda teleksi yapraklara ve alt yüzeyde böbrek biçimli spor keselerine sahip çok yıllık eğrelti.",
            "en": "Perennial fern with 50–120 cm pinnate fronds in a rosette and kidney-shaped sori underneath.",
        },
        "distribution_tr": {
            "tr": "Nemli orman altları ve dere vadileri (Batı Karadeniz genel literatür notu; alt-bölge doğrulaması bekliyor).",
            "en": "Damp forest floors and stream valleys (general Western Black Sea note; sub-region verification pending).",
        },
        "toxic_compounds": {
            "tr": "Floroglusinol türevleri (filisin / filisik asit) ve tiyaminaz enzimi.",
            "en": "Phloroglucinol derivatives (filicin / filicic acid) and thiaminase enzyme.",
        },
        "health_risks": {
            "tr": "Yüksek alımlarda sindirim tahrişi, görme bozuklukları ve nöromüsküler etkiler; hayvanlarda B1 vitamini eksikliği riski.",
            "en": "Digestive irritation, visual disturbances, and neuromuscular effects at high intake; thiamine deficiency risk in livestock.",
        },
        "blindspots": {
            "tr": [
                "Batı Karadeniz alt bölgeleri için doğrulanmış yerel kayıt henüz bağlanmamıştır.",
                "Doğrudan toksikoloji kaynağı eksiktir.",
            ],
            "en": [
                "Verified sub-regional records for the Western Black Sea have not yet been linked.",
                "Direct toxicology reference is missing.",
            ],
        },
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Pteridophyta).",
            "Veterinary phytotoxicology literature (phloroglucinols & thiaminase).",
        ],
    },
    {
        "id": "tb-04",
        "common_name": {"tr": "Yüksük Otu", "en": "Rusty Foxglove"},
        "scientific_name": "Digitalis ferruginea",
        "family": {"tr": "Plantaginaceae (Sinirotugiller)", "en": "Plantaginaceae (Plantain Family)"},
        "taxonomy_status": {"tr": "Alt Tür Kontrolü", "en": "Subspecies Check"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen Kayıt", "en": "Supported Record"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Trabzon", "Trabzon-Maçka"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/35/Digitalis_ferruginea.jpg",
        "image_credit": "Wikimedia Commons (Public Domain — Curtis's Botanical Magazine)",
        "morphology": {
            "tr": "Uzun salkım halinde dizilmiş pas rengi–sarımsı, ağsı damarlı çan biçimli çiçeklere sahip iki veya çok yıllık otsu bitki.",
            "en": "Biennial or perennial herb with dense spikes of rusty-yellowish bell-shaped flowers with netted venation.",
        },
        "distribution_tr": {
            "tr": "Karadeniz meraları, orman kenarları ve yol şevleri (Trabzon ve Trabzon-Maçka çevresi kayıtları).",
            "en": "Black Sea pastures, forest margins, and roadsides (records around Trabzon and Trabzon-Maçka).",
        },
        "toxic_compounds": {
            "tr": "Kardiyak glikozitler (digitoksin, gitoksin, lanatozit türevleri).",
            "en": "Cardiac glycosides (digitoxin, gitoxin, lanatoside derivatives).",
        },
        "health_risks": {
            "tr": "Kalp kası ve ritmi üzerinde ciddi toksik etki; bulantı, görme değişiklikleri ve tehlikeli aritmiler.",
            "en": "Direct cardiotoxic effects; nausea, visual disturbances, and potentially fatal cardiac arrhythmias.",
        },
        "blindspots": {
            "tr": [
                "Alt tür düzeyinde taksonomik netleştirme gereklidir.",
                "Doğrudan toksikoloji kaynağı eşleştirmesi eksiktir.",
            ],
            "en": [
                "Subspecies-level taxonomic clarification is needed.",
                "Direct toxicology reference mapping is missing.",
            ],
        },
        "references": [
            "Trabzon İli ve İlçelerindeki Mera Alanlarındaki Önemli Yabancı Ot Türleri (2014).",
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
        ],
    },
    {
        "id": "tb-05",
        "common_name": {"tr": "Tatula", "en": "Jimsonweed / Thorn Apple"},
        "scientific_name": "Datura stramonium",
        "family": {"tr": "Solanaceae (Patlıcangiller)", "en": "Solanaceae (Nightshade Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen (Dar Kapsam)", "en": "Supported (Narrow Scope)"},
        "tox_verified": True,
        "tox_label": {"tr": "Sağlık Rehberi Eşleşmeli", "en": "Health Guide Aligned"},
        "regions": ["Trabzon-Maçka"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/e/e5/Datura_stramonium_769381506.jpg",
        "image_credit": "Wikimedia Commons / iNaturalist (CC BY-SA 4.0 — Carlo Brescia)",
        "morphology": {
            "tr": "Keskin kokulu, dişli kenarlı iri yapraklara, huni biçimli çiçeklere ve üzeri dikenli kapsül meyvelere sahip tek yıllık bitki.",
            "en": "Annual herb with strong odor, large toothed leaves, funnel-shaped flowers, and spiny seed capsules.",
        },
        "distribution_tr": {
            "tr": "Tarla kenarları ve boş alanlar (mevcut taramada Trabzon-Maçka kaydı üzerinden).",
            "en": "Field edges and disturbed ground (represented via Trabzon-Maçka record in current scan).",
        },
        "toxic_compounds": {
            "tr": "Tropan alkaloitleri: hiyosiyamin, atropin, skopolamin.",
            "en": "Tropane alkaloids: hyoscyamine, atropine, scopolamine.",
        },
        "health_risks": {
            "tr": "Şiddetli antikolinerjik zehirlenme; yüksek ateş, kızarık kuru cilt, ajitasyon, halüsinasyon ve nöbet riski.",
            "en": "Severe anticholinergic poisoning; fever, flushed dry skin, agitation, hallucinations, and seizures.",
        },
        "blindspots": {
            "tr": ["Mevcut taramada yalnızca Trabzon-Maçka kaydıyla temsil edilmektedir; diğer Karadeniz illeri için veri eksiktir."],
            "en": ["Represented mainly by a Trabzon-Maçka record in the current scan; broader Black Sea coverage is limited."],
        },
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi.",
        ],
    },
    {
        "id": "tb-06",
        "common_name": {"tr": "Banotu", "en": "Black Henbane"},
        "scientific_name": "Hyoscyamus niger",
        "family": {"tr": "Solanaceae (Patlıcangiller)", "en": "Solanaceae (Nightshade Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen (Dar Kapsam)", "en": "Supported (Narrow Scope)"},
        "tox_verified": True,
        "tox_label": {"tr": "Sağlık Rehberi Eşleşmeli", "en": "Health Guide Aligned"},
        "regions": ["Trabzon-Maçka"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Hyoscyamus_niger.jpg",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0)",
        "morphology": {
            "tr": "Yapışkan tüylü, ağır kokulu gövde; kirli sarı zemin üzerine mor damarlı çiçekler ve kapaklı kapsül meyveler.",
            "en": "Sticky, foul-smelling stems with yellowish purple-veined funnel flowers and lidded capsule fruits.",
        },
        "distribution_tr": {
            "tr": "Yol kenarları, taşlık alanlar ve mera çevreleri (Trabzon-Maçka kaydı).",
            "en": "Roadsides, rocky places, and pasture margins (Trabzon-Maçka record).",
        },
        "toxic_compounds": {
            "tr": "Tropan alkaloitleri: hiyosiyamin, skopolamin.",
            "en": "Tropane alkaloids: hyoscyamine, scopolamine.",
        },
        "health_risks": {
            "tr": "Merkezi sinir sistemi etkileri, göz bebeği büyümesi, taşikardi ve solunum yetmezliği riski.",
            "en": "Central nervous system effects, mydriasis, tachycardia, and potential respiratory failure.",
        },
        "blindspots": {
            "tr": ["Dar coğrafi kapsama sahip; tam toksikolojik atıf detayı beklemede."],
            "en": ["Narrow geographic scope; exact toxicology citation details are pending."],
        },
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi.",
        ],
    },
    {
        "id": "tb-07",
        "common_name": {"tr": "İtüzümü", "en": "Black Nightshade"},
        "scientific_name": "Solanum nigrum",
        "family": {"tr": "Solanaceae (Patlıcangiller)", "en": "Solanaceae (Nightshade Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen (Dar Kapsam)", "en": "Supported (Narrow Scope)"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Trabzon-Maçka"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/88/Solanum_nigrum_001.JPG",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0 — Llez)",
        "morphology": {
            "tr": "Beyaz yıldızsı çiçekli ve olgunlaştığında koyu mor-siyah yuvarlak meyveler veren tek yıllık otsu bitki.",
            "en": "Annual herb with small white star-shaped flowers and round dark purple-black berries.",
        },
        "distribution_tr": {
            "tr": "Nemli topraklar, bahçe ve yol kenarları (Trabzon-Maçka kaydı).",
            "en": "Moist soils, gardens, and roadsides (Trabzon-Maçka record).",
        },
        "toxic_compounds": {
            "tr": "Steroidal glikoalkaloitler: solanin, kakonin.",
            "en": "Steroidal glycoalkaloids: solanine, chaconine.",
        },
        "health_risks": {
            "tr": "Karın ağrısı, bulantı, kusma, ishal ve yüksek alımlarda nörolojik/kardiyak bulgular.",
            "en": "Abdominal pain, nausea, vomiting, diarrhea, and neurological/cardiac signs at higher doses.",
        },
        "blindspots": {
            "tr": ["Doğrudan toksikoloji kaynağı eşleştirmesi eksik; bölgesel kapsam dar."],
            "en": ["Direct toxicology source mapping is missing; regional coverage is narrow."],
        },
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "Steroidal glycoalkaloid toxicology literature.",
        ],
    },
    {
        "id": "tb-08",
        "common_name": {"tr": "Yaban Yasemini / Sofur", "en": "Bittersweet Nightshade"},
        "scientific_name": "Solanum dulcamara",
        "family": {"tr": "Solanaceae (Patlıcangiller)", "en": "Solanaceae (Nightshade Family)"},
        "taxonomy_status": {"tr": "Doğrulanmış", "en": "Verified"},
        "geo_verified": True,
        "geo_label": {"tr": "Desteklenen (Dar Kapsam)", "en": "Supported (Narrow Scope)"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Trabzon-Maçka"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/6/64/Solanum_dulcamara_01.jpg",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0 — Bjoertvedt)",
        "morphology": {
            "tr": "Tırmanıcı gövdeli, mor çiçekli ve olgunlaştığında parlak kırmızı oval meyveler taşıyan bitki.",
            "en": "Scrambling vine-like plant with purple flowers and bright red oval berries when ripe.",
        },
        "distribution_tr": {
            "tr": "Dere kenarları ve nemli çalılıklar (Trabzon-Maçka kaydı).",
            "en": "Stream banks and damp thickets (Trabzon-Maçka record).",
        },
        "toxic_compounds": {
            "tr": "Steroidal glikoalkaloitler (solanin, solamargin) ve saponinler.",
            "en": "Steroidal glycoalkaloids (solanine, solamargine) and saponins.",
        },
        "health_risks": {
            "tr": "Parlak kırmızı meyvelerinin yutulmasıyla bulantı, kusma, ishal ve halsizlik görülebilir.",
            "en": "Ingestion of bright red berries can cause nausea, vomiting, diarrhea, and lethargy.",
        },
        "blindspots": {
            "tr": ["Geniş bölgesel dağılım haritalaması ve doğrudan toksikoloji kaynağı eksik."],
            "en": ["Broad regional distribution mapping and direct toxicology citation are missing."],
        },
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "Pediatric and veterinary plant toxicology references.",
        ],
    },
    {
        "id": "tb-09",
        "common_name": {"tr": "Deniz Üzümü / Şeytançamı", "en": "Ephedra / Joint Pine"},
        "scientific_name": "Ephedra major",
        "family": {"tr": "Ephedraceae (Denizüzümügiller)", "en": "Ephedraceae (Joint-fir Family)"},
        "taxonomy_status": {"tr": "Doğrulama Bekliyor", "en": "Verification Pending"},
        "geo_verified": True,
        "geo_label": {"tr": "Genel Bölge Notu", "en": "General Zone Note"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Karadeniz Genel"],
        "image_url": None,
        "image_credit": {"tr": "Doğrulanmış görsel bağlantısı bekleniyor", "en": "Verified image link pending"},
        "morphology": {
            "tr": "Eklemli yeşil dallara ve pulsu yapraklara sahip çalımsı bitki; olgunlaştığında kırmızımsı brakteli kozalakçıklar taşır.",
            "en": "Shrubby plant with jointed green stems, scale-like leaves, and reddish-bracted cones.",
        },
        "distribution_tr": {
            "tr": "Kayalık yamaçlar ve kurak mikro-iklim cepleri (Karadeniz genel notu).",
            "en": "Rocky slopes and dry micro-pockets (general Black Sea note).",
        },
        "toxic_compounds": {
            "tr": "Sempatomimetik alkaloitler: efedrin, psödoefedrin.",
            "en": "Sympathomimetic alkaloids: ephedrine, pseudoephedrine.",
        },
        "health_risks": {
            "tr": "Tansiyon yükselmesi, çarpıntı, ritim bozukluğu ve sinir sistemi uyarımı riski.",
            "en": "Risk of elevated blood pressure, palpitations, arrhythmia, and central nervous stimulation.",
        },
        "blindspots": {
            "tr": ["Karadeniz alt-bölge kayıtları ve yerel halk adı eşleşmeleri ek doğrulama gerektirir."],
            "en": ["Black Sea sub-regional records and vernacular name mappings require further verification."],
        },
        "references": [
            "Flora Anatolica / Regional Ephedra distribution notes.",
            "Pharmacognosy and sympathomimetic alkaloid toxicology literature.",
        ],
    },
    {
        "id": "tb-10",
        "common_name": {"tr": "Kara Ardıç", "en": "Savin Juniper"},
        "scientific_name": "Juniperus sabina",
        "family": {"tr": "Cupressaceae (Servigiller)", "en": "Cupressaceae (Cypress Family)"},
        "taxonomy_status": {"tr": "İnceleme Gerekli", "en": "Review Needed"},
        "geo_verified": False,
        "geo_label": {"tr": "Doğrulama Bekliyor", "en": "Verification Pending"},
        "tox_verified": False,
        "tox_label": {"tr": "Toksikoloji Kaynağı Eksik", "en": "Toxicology Source Missing"},
        "regions": ["Batı Karadeniz"],
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/03/Juniperus_sabina_001.JPG",
        "image_credit": "Wikimedia Commons (CC BY-SA 3.0 — Llez)",
        "morphology": {
            "tr": "Yayılıcı çalı formunda, ezildiğinde keskin kokulu pulsu yapraklara ve koyu mavi-siyah kozalaklara sahip bitki.",
            "en": "Low spreading shrub with pungent scale-like foliage and dark bluish-black berry-like cones.",
        },
        "distribution_tr": {
            "tr": "Yüksek kesimler ve kayalık yamaçlar (Batı Karadeniz genel notu; doğrulama bekliyor).",
            "en": "Higher elevations and rocky slopes (general Western Black Sea note; verification pending).",
        },
        "toxic_compounds": {
            "tr": "Uçucu yağ bileşenleri (sabinol, sabinil asetat) ve podofillotoksin türevleri.",
            "en": "Volatile oil constituents (sabinol, sabinyl acetate) and podophyllotoxin derivatives.",
        },
        "health_risks": {
            "tr": "Sindirim tahrişi, böbrek etkilenmesi, nörolojik bulgular ve gebelikte risk; hayvanlarda ağır toksisite.",
            "en": "Gastrointestinal irritation, renal effects, neurological signs, pregnancy risk, and severe livestock toxicity.",
        },
        "blindspots": {
            "tr": ["Batı Karadeniz özelinde güncel saha kaydı ve toksikoloji kaynağı henüz doğrulanmamıştır."],
            "en": ["Updated field record in the Western Black Sea and toxicology source remain unverified."],
        },
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Cupressaceae).",
            "Veterinary and medical toxicology sources (sabinyl acetate).",
        ],
    },
]

UI = {
    "tr": {
        "subtitle": "Genelleştirilmiş Şehir/Bölge Kapsamı, Bilimsel Veri Boşlukları (Blind Spot) ve Güvenlik Rehberi",
        "banner": "**Zehirlenme Şüphesi mi Var?** Belirti beklemeden **114 UZEM** veya acil durumlarda **112** ile iletişime geçin. Uzman tavsiyesi olmadan kusturmayın veya müdahale etmeyin.",
        "tabs": ["🗺️ Harita & Bölge", "🌿 Bitki Kataloğu", "📊 Blind Spot Analizi", "🚨 Güvenlik Rehberi"],
        "map_title": "Şehir Sınırları Renkli Kapsam Haritası",
        "map_note": "Kesin nokta koordinat paylaşılmaz; seçili türün bulunduğu şehir/bölge sınırları seçilen bölge rengiyle (varsayılan turuncu) tüm alan boyunca kaplanır.",
        "zone_color": "Bölge Kaplama Rengi",
        "colors": {"Turuncu (Orange)": "#F97316", "Orman Yeşili (Green)": "#2D6A4F", "Mavi (Blue)": "#0284C7", "Mor (Purple)": "#7C3AED"},
        "search_lbl": "Tür veya familya ara",
        "search_ph": "Örn: Güzelavrat, Atropa, Solanaceae...",
        "filter_lbl": "Filtrele",
        "filters": [
            "Tümü (10)",
            "Coğrafi Kaydı Desteklenenler (8)",
            "Coğrafi Doğrulama Bekleyenler (2)",
            "Toksikoloji Kaynağı Eksik Olanlar (7)",
        ],
        "pick_lbl": "Tür seçin",
        "active_zones": "Haritada Sınırları Boyanan Şehir / Bölgeler",
        "coord_disclaimer": "Not: Harita sınırları genelleştirilmiş il/bölge alanlarını gösterir; kesin konum paylaşılmaz.",
        "taxonomy": "Taksonomi",
        "distribution": "Genelleştirilmiş Yayılış",
        "morphology": "Ayırt Edici Özellikler",
        "tox_comp": "Toksik Bileşenler",
        "risks": "Sağlık Riskleri",
        "blindspot": "Blind Spot Notları",
        "refs": "Bilimsel Kaynaklar",
        "cat_title": "Zehirli Bitki Kataloğu (10 Tür)",
        "cat_desc": "Doğrulanmış gerçek bitki görselleri, fiziksel özellikleri, riskleri, blind spot notları ve kaynakçaları aşağıda yer alır.",
        "ana_title": "Bilimsel Kapsam ve Blind Spot Özeti",
        "kpis": ["Pilot Tür", "Coğrafi Kayıt", "Toksikoloji Eksik", "Blind Spot Bayraklı"],
        "bars": [
            ("Taksonomik Netlik (7/10 — %70)", 0.70),
            ("Coğrafi Kayıt Desteği (8/10 — %80)", 0.80),
            ("Sağlık Rehberi Eşleşmesi (3/10 — %30)", 0.30),
            ("Çok İlli Bölge Temsili (4/10 — %40)", 0.40),
        ],
        "safe_title": "Zehirlenme Durumunda Güvenlik Rehberi",
        "safe_sub": "Bu sayfa tıbbi tanı veya tedavi yerine geçmez; olası durumlarda resmi acil ve danışma hatlarına yönlendirir.",
        "h114": "### ☎️ 114 — Ulusal Zehir Danışma Merkezi (UZEM)\nT.C. Sağlık Bakanlığı bünyesinde **7/24 ücretsiz** hizmet verir. Şüphe anında belirti beklemeden arayın.",
        "h112": "### 🚑 112 — Acil Çağrı Merkezi\nBilinç değişikliği, nefes darlığı, nöbet, çarpıntı veya hızlı kötüleşme halinde vakit kaybetmeden 112'yi arayın.",
        "dos_title": "Yapılması Gerekenler",
        "dos": [
            "Belirti ortaya çıkmasını beklemeden 114 veya 112 ile iletişime geçin.",
            "Ağızdaki bitki parçalarını dikkatle çıkarın; cilt veya göz temasında bol suyla yıkayın.",
            "Sağlık ekiplerinin değerlendirmesi için bitkinin fotoğrafını çekin veya güvenli biçimde örnek alın.",
            "Hangi kısmın, ne kadar ve ne zaman alındığını sağlık görevlilerine aktarın.",
        ],
        "donts_title": "Kaçınılması Gerekenler",
        "donts": [
            "Uzman önerisi olmadan kusturmaya çalışmayın.",
            "Süt, yoğurt, tuzlu su veya karışım içirmeyin.",
            "Yabani meyveleri yenilebilir meyvelerle karıştırıp tadına bakmayın.",
        ],
    },
    "en": {
        "subtitle": "Generalized City/Region Coverage, Scientific Blind Spots, and Safety Guide",
        "banner": "**Suspected Poisoning?** Do not wait for symptoms—contact **114 UZEM** (National Poison Center in Türkiye) or **112** in emergencies. Do not induce vomiting without medical guidance.",
        "tabs": ["🗺️ Map & Regions", "🌿 Plant Catalog", "📊 Blind Spot Analysis", "🚨 Safety Guide"],
        "map_title": "City-Boundary Colored Coverage Map",
        "map_note": "Exact coordinates are never shared; city/region boundaries where the selected species occurs are shaded across the area with the chosen color (orange by default).",
        "zone_color": "Zone Fill Color",
        "colors": {"Orange": "#F97316", "Forest Green": "#2D6A4F", "Blue": "#0284C7", "Purple": "#7C3AED"},
        "search_lbl": "Search species or family",
        "search_ph": "e.g., Nightshade, Atropa, Solanaceae...",
        "filter_lbl": "Filter",
        "filters": [
            "All (10)",
            "Supported Geographic Record (8)",
            "Geographic Verification Pending (2)",
            "Toxicology Source Missing (7)",
        ],
        "pick_lbl": "Select a species",
        "active_zones": "Shaded City / Region Boundaries on Map",
        "coord_disclaimer": "Note: Boundaries show generalized city/region zones only; exact locations are never disclosed.",
        "taxonomy": "Taxonomy",
        "distribution": "Generalized Distribution",
        "morphology": "Key Characteristics",
        "tox_comp": "Toxic Compounds",
        "risks": "Health Risks",
        "blindspot": "Blind Spot Notes",
        "refs": "Scientific References",
        "cat_title": "Toxic Plant Catalog (10 Species)",
        "cat_desc": "Verified real plant photographs, key traits, risks, blind spot notes, and references organized per species.",
        "ana_title": "Scientific Coverage & Blind Spot Overview",
        "kpis": ["Pilot Species", "Geo-Supported", "Missing Toxicology", "Blind Spot Flagged"],
        "bars": [
            ("Taxonomic Clarity (7/10 — 70%)", 0.70),
            ("Geographic Record Support (8/10 — 80%)", 0.80),
            ("Health Guide Alignment (3/10 — 30%)", 0.30),
            ("Multi-Province Spread (4/10 — 40%)", 0.40),
        ],
        "safe_title": "Poisoning Safety Guide",
        "safe_sub": "This section does not provide medical diagnosis or treatment; it directs users to official emergency and poison guidance.",
        "h114": "### ☎️ 114 — National Poison Information Center (UZEM)\nFree **24/7** poison consultation under the Ministry of Health of Türkiye. Call immediately without waiting for symptoms.",
        "h112": "### 🚑 112 — Emergency Call Center\nCall **112** immediately in case of altered consciousness, breathing difficulty, seizures, palpitations, or rapid worsening.",
        "dos_title": "What to Do",
        "dos": [
            "Contact 114 or 112 right away without waiting for symptoms to appear.",
            "Carefully remove plant fragments from the mouth; rinse skin or eyes thoroughly with clean water.",
            "Take a clear photo of the plant or keep a safe sample so responders can identify it.",
            "Share which plant part, how much, and approximately when it was ingested.",
        ],
        "donts_title": "What to Avoid",
        "donts": [
            "Do not induce vomiting unless instructed by a medical professional.",
            "Do not give milk, yogurt, salt water, or herbal mixtures.",
            "Never taste wild berries assuming they resemble edible fruit.",
        ],
    },
}


def render_boundary_map(regions: list[str], fill_hex: str, lang: str) -> str:
    polygons_js = []
    for r in regions:
        poly = CITY_POLYGONS.get(r)
        if poly:
            label = poly[lang]
            coords = poly["coords"]
            polygons_js.append(f'{{label: "{label}", coords: {coords}}}')
    polys_str = "[" + ", ".join(polygons_js) + "]"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8"/>
      <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
      <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
      <style>
        html, body, #map {{ margin: 0; padding: 0; width: 100%; height: 340px; border-radius: 10px; }}
      </style>
    </head>
    <body>
      <div id="map"></div>
      <script>
        var map = L.map('map').setView([41.25, 36.2], 6);
        L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
          attribution: '&copy; OpenStreetMap contributors',
          maxZoom: 18
        }}).addTo(map);

        var zones = {polys_str};
        var group = [];
        zones.forEach(function(z) {{
          var layer = L.polygon(z.coords, {{
            color: '{fill_hex}',
            weight: 2.5,
            fillColor: '{fill_hex}',
            fillOpacity: 0.45
          }}).addTo(map);
          layer.bindPopup('<b>' + z.label + '</b>');
          group.push(layer);
        }});
        if (group.length > 0) {{
          var fg = L.featureGroup(group);
          map.fitBounds(fg.getBounds().pad(0.25));
        }}
      </script>
    </body>
    </html>
    """


def render_plant_image(plant: dict, lang: str) -> None:
    url = plant.get("image_url")
    if url:
        st.image(url, use_container_width=True)
        st.caption(plant["image_credit"])
    else:
        components.html(fallback_svg(plant["scientific_name"]), height=182)
        credit = plant["image_credit"]
        st.caption(credit[lang] if isinstance(credit, dict) else credit)


# --- ÜST DİL SEÇİCİ & BAŞLIK ---
top_c1, top_c2 = st.columns([5, 1])
with top_c2:
    lang_choice = st.selectbox("Language / Dil", ["TR", "EN"], index=0)
lang = lang_choice.lower()
t = UI[lang]

st.markdown(
    f"""
    <div class="main-header">
        <div class="main-title">🌿 MaPlant</div>
        <div class="main-sub">{t["subtitle"]}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.warning(t["banner"])
st.markdown('<hr class="section-divider"/>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(t["tabs"])

# 1. HARİTA & BÖLGE SEKMESİ
with tab1:
    st.subheader(t["map_title"])
    st.info(t["map_note"])

    col_side, col_main = st.columns([1.15, 1.85], gap="large")

    with col_side:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        q = st.text_input(t["search_lbl"], placeholder=t["search_ph"])
        f_idx = st.selectbox(t["filter_lbl"], range(len(t["filters"])), format_func=lambda i: t["filters"][i])
        color_name = st.selectbox(t["zone_color"], list(t["colors"].keys()), index=0)
        fill_hex = t["colors"][color_name]

        filtered = []
        for p in PLANTS:
            match_q = (
                not q.strip()
                or q.lower() in p["common_name"][lang].lower()
                or q.lower() in p["scientific_name"].lower()
                or q.lower() in p["family"][lang].lower()
            )
            if not match_q:
                continue
            if f_idx == 1 and not p["geo_verified"]:
                continue
            if f_idx == 2 and p["geo_verified"]:
                continue
            if f_idx == 3 and p["tox_verified"]:
                continue
            filtered.append(p)

        if not filtered:
            st.warning("No matching species / Eşleşen tür bulunamadı.")
            selected = PLANTS[0]
        else:
            labels = [f"{p['common_name'][lang]} ({p['scientific_name']})" for p in filtered]
            picked = st.radio(t["pick_lbl"], labels)
            selected = filtered[labels.index(picked)]
        st.markdown("</div>", unsafe_allow_html=True)

    with col_main:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown(f"### {selected['common_name'][lang]} — *{selected['scientific_name']}*")
        st.markdown(
            f'<span class="tag-pill">{selected["family"][lang]}</span>'
            f'<span class="tag-pill {"" if selected["geo_verified"] else "tag-warn"}">{selected["geo_label"][lang]}</span>'
            f'<span class="tag-pill {"" if selected["tox_verified"] else "tag-alert"}">{selected["tox_label"][lang]}</span>',
            unsafe_allow_html=True,
        )

        st.markdown(f"**{t['active_zones']}:**", unsafe_allow_html=True)
        chips_html = ""
        for r in selected["regions"]:
            zone = CITY_POLYGONS.get(r, {"tr": r, "en": r})
            chips_html += (
                f'<span class="city-chip" style="background-color:{fill_hex};">'
                f'{zone[lang]}</span>'
            )
        st.markdown(chips_html, unsafe_allow_html=True)

        components.html(render_boundary_map(selected["regions"], fill_hex, lang), height=350)
        st.caption(t["coord_disclaimer"])

        st.markdown('<hr class="section-divider"/>', unsafe_allow_html=True)
        st.markdown(f"**{t['distribution']}:** {selected['distribution_tr'][lang]}")
        st.markdown(f"**{t['blindspot']}:** " + " • ".join(selected["blindspots"][lang]))
        st.markdown("</div>", unsafe_allow_html=True)

# 2. BİTKİ KATALOĞU SEKMESİ
with tab2:
    st.subheader(t["cat_title"])
    st.write(t["cat_desc"])
    st.markdown('<hr class="section-divider"/>', unsafe_allow_html=True)

    for idx in range(0, len(PLANTS), 2):
        row_cols = st.columns(2, gap="large")
        for col_i, p in enumerate(PLANTS[idx : idx + 2]):
            with row_cols[col_i]:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                render_plant_image(p, lang)
                st.markdown(
                    f"### {p['common_name'][lang]} <span style='font-size:1rem;font-weight:400;'>(*{p['scientific_name']}*)</span>",
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f'<span class="tag-pill">{p["family"][lang]}</span>'
                    f'<span class="tag-pill">{t["taxonomy"]}: {p["taxonomy_status"][lang]}</span>'
                    f'<span class="tag-pill {"" if p["tox_verified"] else "tag-alert"}">{p["tox_label"][lang]}</span>',
                    unsafe_allow_html=True,
                )
                st.markdown('<hr class="section-divider"/>', unsafe_allow_html=True)
                st.write(f"**{t['morphology']}:** {p['morphology'][lang]}")
                st.write(f"**{t['distribution']}:** {p['distribution_tr'][lang]}")
                st.write(f"**{t['tox_comp']}:** {p['toxic_compounds'][lang]}")
                st.write(f"**{t['risks']}:** {p['health_risks'][lang]}")
                st.write(f"**{t['blindspot']}:** " + " | ".join(p["blindspots"][lang]))
                with st.expander(t["refs"]):
                    for ref in p["references"]:
                        st.write(f"- {ref}")
                st.markdown("</div>", unsafe_allow_html=True)

# 3. BLIND SPOT ANALİZİ SEKMESİ
with tab3:
    st.subheader(t["ana_title"])
    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric(t["kpis"][0], "10")
    m2.metric(t["kpis"][1], "8 / 10")
    m3.metric(t["kpis"][2], "7 / 10")
    m4.metric(t["kpis"][3], "10 / 10")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="info-card">', unsafe_allow_html=True)
    for lbl, val in t["bars"]:
        st.write(f"**{lbl}**")
        st.progress(val)
    st.markdown("</div>", unsafe_allow_html=True)

# 4. GÜVENLİK REHBERİ SEKMESİ
with tab4:
    st.subheader(t["safe_title"])
    st.caption(t["safe_sub"])

    hc1, hc2 = st.columns(2, gap="large")
    with hc1:
        st.error(t["h114"])
    with hc2:
        st.warning(t["h112"])

    st.markdown('<hr class="section-divider"/>', unsafe_allow_html=True)
    dc1, dc2 = st.columns(2, gap="large")
    with dc1:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown(f"### ✅ {t['dos_title']}")
        for item in t["dos"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)
    with dc2:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown(f"### ⛔ {t['donts_title']}")
        for item in t["donts"]:
            st.write(f"- {item}")
        st.markdown("</div>", unsafe_allow_html=True)
