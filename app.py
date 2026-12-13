import streamlit as st

st.set_page_config(
    page_title="MaPlant",
    page_icon="🌿",
    layout="wide",
)

# --- KOYU TEMA UYUMLU DÜZEN & KART STİLLERİ ---
st.markdown(
    """
    <style>
        .main-header {
            background: linear-gradient(135deg, #132A1E 0%, #1E3F2E 100%);
            border: 1px solid #2F5D46;
            border-radius: 14px;
            padding: 18px 24px;
            margin-bottom: 14px;
        }
        .main-title {
            font-size: 2rem;
            font-weight: 800;
            color: #E9F5EE;
            margin: 0;
            letter-spacing: 0.3px;
        }
        .main-sub {
            color: #B7D4C4;
            font-size: 0.95rem;
            margin-top: 4px;
        }
        .info-card {
            background-color: #161B19;
            border: 1px solid #2A342F;
            border-radius: 12px;
            padding: 16px 18px;
            margin-bottom: 14px;
        }
        .tag-pill {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            margin-right: 6px;
            margin-bottom: 6px;
            background-color: #21342A;
            color: #A7F3D0;
            border: 1px solid #2F5240;
        }
        .tag-warn {
            background-color: #362417;
            color: #FCD34D;
            border: 1px solid #69431E;
        }
        .tag-alert {
            background-color: #381B1B;
            color: #FCA5A5;
            border: 1px solid #6E2C2C;
        }
        .city-chip {
            display: inline-block;
            padding: 5px 12px;
            border-radius: 8px;
            font-size: 0.84rem;
            font-weight: 700;
            margin-right: 8px;
            margin-bottom: 8px;
            color: #FFFFFF;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- ŞEHİR / BÖLGE GENELLEŞTİRİLMİŞ MERKEZLERİ (Kesin konum değildir) ---
CITY_ZONES = {
    "Sinop": {"lat": 42.023, "lon": 35.153, "color": "#22C55E", "tr": "Sinop Çevresi (Genel)", "en": "Sinop Area (General)"},
    "Trabzon": {"lat": 41.002, "lon": 39.716, "color": "#38BDF8", "tr": "Trabzon Çevresi (Genel)", "en": "Trabzon Area (General)"},
    "Trabzon-Maçka": {"lat": 40.815, "lon": 39.610, "color": "#F59E0B", "tr": "Trabzon / Maçka Hattı (Genel)", "en": "Trabzon / Maçka Zone (General)"},
    "Artvin": {"lat": 41.182, "lon": 41.818, "color": "#A855F7", "tr": "Artvin Çevresi (Genel)", "en": "Artvin Area (General)"},
    "Samsun": {"lat": 41.286, "lon": 36.330, "color": "#14B8A6", "tr": "Samsun Çevresi (Genel)", "en": "Samsun Area (General)"},
    "Bolu": {"lat": 40.732, "lon": 31.608, "color": "#FB7185", "tr": "Bolu Çevresi (Genel)", "en": "Bolu Area (General)"},
    "Batı Karadeniz": {"lat": 41.350, "lon": 32.500, "color": "#F97316", "tr": "Batı Karadeniz (Genel Bölge)", "en": "Western Black Sea (General Zone)"},
    "Karadeniz Genel": {"lat": 41.200, "lon": 36.500, "color": "#EAB308", "tr": "Karadeniz Kuşağı (Genel Bölge)", "en": "Black Sea Belt (General Zone)"},
}


def plant_svg(accent: str, leaf_color: str, berry_color: str, title: str) -> str:
    return f"""
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 240" style="width:100%;height:155px;border-radius:10px;display:block;">
      <defs>
        <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#14221B"/>
          <stop offset="100%" stop-color="{accent}"/>
        </linearGradient>
      </defs>
      <rect width="640" height="240" fill="url(#bgGrad)"/>
      <circle cx="530" cy="52" r="78" fill="rgba(255,255,255,0.04)"/>
      <circle cx="110" cy="205" r="95" fill="rgba(255,255,255,0.03)"/>
      <!-- Gövde ve yapraklar -->
      <path d="M320 225 C315 160, 325 105, 318 52" stroke="{leaf_color}" stroke-width="6" fill="none" stroke-linecap="round"/>
      <path d="M319 165 C265 155, 225 120, 205 92 C245 95, 285 118, 319 165 Z" fill="{leaf_color}" opacity="0.9"/>
      <path d="M321 140 C375 128, 418 95, 442 66 C400 70, 358 95, 321 140 Z" fill="{leaf_color}" opacity="0.82"/>
      <path d="M319 112 C272 95, 242 68, 228 42 C264 48, 295 72, 319 112 Z" fill="{leaf_color}" opacity="0.75"/>
      <!-- Meyve / çiçek vurguları -->
      <circle cx="235" cy="108" r="9" fill="{berry_color}"/>
      <circle cx="412" cy="84" r="10" fill="{berry_color}"/>
      <circle cx="352" cy="72" r="8" fill="{berry_color}"/>
      <circle cx="262" cy="64" r="7" fill="{berry_color}"/>
      <rect x="18" y="194" width="604" height="32" rx="8" fill="rgba(10,16,13,0.68)"/>
      <text x="30" y="215" fill="#E9F5EE" font-family="Arial, sans-serif" font-size="14" font-weight="bold">{title}</text>
    </svg>
    """


# --- 10 PİLOT TÜR (TR + EN) ---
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış",
            "en": "Botanical reference visual | Species ID: Verified",
        },
        "svg": plant_svg("#2B1B3D", "#3F7D58", "#9D4EDD", "Atropa belladonna — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış (1960 kayıt notlu)",
            "en": "Botanical reference visual | Species ID: Verified (1960 record note)",
        },
        "svg": plant_svg("#1A3828", "#4D8B63", "#E9D8A6", "Helleborus orientalis — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Yerel kayıt ve teşhis doğrulaması bekleniyor",
            "en": "Botanical reference visual | Local record & ID verification pending",
        },
        "svg": plant_svg("#173629", "#2E8B57", "#A3B18A", "Dryopteris filix-mas — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Alt tür düzeyinde doğrulama notlu",
            "en": "Botanical reference visual | Subspecies-level verification noted",
        },
        "svg": plant_svg("#3B2314", "#6B8E23", "#E07A5F", "Digitalis ferruginea — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış",
            "en": "Botanical reference visual | Species ID: Verified",
        },
        "svg": plant_svg("#1D2E2B", "#4A7C59", "#F4A261", "Datura stramonium — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış",
            "en": "Botanical reference visual | Species ID: Verified",
        },
        "svg": plant_svg("#2E2818", "#6B705C", "#E9C46A", "Hyoscyamus niger — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış",
            "en": "Botanical reference visual | Species ID: Verified",
        },
        "svg": plant_svg("#17202A", "#3B7A57", "#6C757D", "Solanum nigrum — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Tür teşhisi: Doğrulanmış",
            "en": "Botanical reference visual | Species ID: Verified",
        },
        "svg": plant_svg("#36151E", "#4A7C59", "#E63946", "Solanum dulcamara — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Alt-bölge ve yerel ad doğrulaması bekleniyor",
            "en": "Botanical reference visual | Sub-region & vernacular name verification pending",
        },
        "svg": plant_svg("#26331D", "#6A994E", "#F28482", "Ephedra major — Botanical Reference"),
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
        "visual_note": {
            "tr": "Botanik referans görseli | Batı Karadeniz saha kaydı doğrulaması bekleniyor",
            "en": "Botanical reference visual | Western Black Sea field record verification pending",
        },
        "svg": plant_svg("#162930", "#2A6F97", "#48CAE4", "Juniperus sabina — Botanical Reference"),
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
        "lang_label": "Dil / Language",
        "subtitle": "Map Plant — Genelleştirilmiş Bölgesel Kapsam, Bilimsel Veri Boşlukları (Blind Spot) ve Güvenlik Rehberi",
        "banner": "**Zehirlenme Şüphesi mi Var?** Belirti beklemeden **114 UZEM** veya acil durumlarda **112** ile iletişime geçin. Uzman tavsiyesi olmadan kusturmayın veya müdahale etmeyin.",
        "tabs": ["🗺️ Harita & Bölge", "🌿 Bitki Kataloğu", "📊 Blind Spot Analizi", "🚨 Güvenlik Rehberi"],
        "map_title": "Genelleştirilmiş Şehir ve Bölge Kapsam Haritası",
        "map_note": "Kesin nokta koordinat verilmez; haritada seçili türün ilişkili olduğu şehir/bölge alanları renkli olarak vurgulanır.",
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
        "active_zones": "Haritada Renkli Gösterilen Genelleştirilmiş Şehir / Bölge Alanları",
        "coord_disclaimer": "Not: Harita noktaları yalnızca genelleştirilmiş il/bölge merkezlerini temsil eder; kesin saha konumu paylaşılmaz.",
        "family": "Familya",
        "taxonomy": "Taksonomi",
        "distribution": "Genelleştirilmiş Yayılış",
        "morphology": "Ayırt Edici Özellikler",
        "tox_comp": "Toksik Bileşenler",
        "risks": "Sağlık Riskleri",
        "blindspot": "Blind Spot Notları",
        "refs": "Bilimsel Kaynaklar",
        "cat_title": "Zehirli Bitki Kataloğu (10 Tür)",
        "cat_desc": "Her türün görsel kartı, fiziksel özellikleri, riskleri, blind spot notları ve kaynakçaları aşağıda düzenli olarak sunulur.",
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
        "lang_label": "Language / Dil",
        "subtitle": "Map Plant — Generalized Regional Coverage, Scientific Blind Spots, and Safety Guide",
        "banner": "**Suspected Poisoning?** Do not wait for symptoms—contact **114 UZEM** (National Poison Center in Türkiye) or **112** in emergencies. Do not induce vomiting without medical guidance.",
        "tabs": ["🗺️ Map & Regions", "🌿 Plant Catalog", "📊 Blind Spot Analysis", "🚨 Safety Guide"],
        "map_title": "Generalized City & Regional Coverage Map",
        "map_note": "Exact coordinates are never shared; cities and regions associated with the selected species are highlighted with distinct colors.",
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
        "active_zones": "Color-Coded Generalized City / Regional Zones on Map",
        "coord_disclaimer": "Note: Map points represent generalized city/region centers only; exact field locations are never disclosed.",
        "family": "Family",
        "taxonomy": "Taxonomy",
        "distribution": "Generalized Distribution",
        "morphology": "Key Characteristics",
        "tox_comp": "Toxic Compounds",
        "risks": "Health Risks",
        "blindspot": "Blind Spot Notes",
        "refs": "Scientific References",
        "cat_title": "Toxic Plant Catalog (10 Species)",
        "cat_desc": "Visual reference cards, key traits, health risks, blind spot notes, and references organized per species.",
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

        # Renkli şehir/bölge etiketleri
        st.markdown(f"**{t['active_zones']}:**", unsafe_allow_html=True)
        chips_html = ""
        map_points = []
        for r in selected["regions"]:
            zone = CITY_ZONES.get(r, {"lat": 41.2, "lon": 36.5, "color": "#22C55E", "tr": r, "en": r})
            chips_html += (
                f'<span class="city-chip" style="background-color:{zone["color"]};">'
                f'{zone[lang]}</span>'
            )
            map_points.append({"lat": zone["lat"], "lon": zone["lon"]})
        st.markdown(chips_html, unsafe_allow_html=True)

        # Harita (nokta işaretleyicilerle genelleştirilmiş şehir/bölge görünümü)
        st.map(map_points, zoom=6)
        st.caption(t["coord_disclaimer"])

        st.markdown(f"**{t['distribution']}:** {selected['distribution_tr'][lang]}")
        st.markdown(f"**{t['blindspot']}:** " + " • ".join(selected["blindspots"][lang]))
        st.markdown("</div>", unsafe_allow_html=True)

# 2. BİTKİ KATALOĞU SEKMESİ
with tab2:
    st.subheader(t["cat_title"])
    st.write(t["cat_desc"])

    for idx in range(0, len(PLANTS), 2):
        row_cols = st.columns(2, gap="large")
        for col_i, p in enumerate(PLANTS[idx : idx + 2]):
            with row_cols[col_i]:
                st.markdown('<div class="info-card">', unsafe_allow_html=True)
                st.markdown(p["svg"], unsafe_allow_html=True)
                st.caption(p["visual_note"][lang])
                st.markdown(f"### {p['common_name'][lang]} <span style='font-size:1rem;font-weight:400;'>(*{p['scientific_name']}*)</span>", unsafe_allow_html=True)
                st.markdown(
                    f'<span class="tag-pill">{p["family"][lang]}</span>'
                    f'<span class="tag-pill">{t["taxonomy"]}: {p["taxonomy_status"][lang]}</span>'
                    f'<span class="tag-pill {"" if p["tox_verified"] else "tag-alert"}">{p["tox_label"][lang]}</span>',
                    unsafe_allow_html=True,
                )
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
