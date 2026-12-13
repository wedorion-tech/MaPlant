import streamlit as st

st.set_page_config(
    page_title="MaPlant — Toxic Blindspot",
    page_icon="🌿",
    layout="wide",
)

# --- VERİ SETİ (10 Pilot Tür + Kaynakçalar + Blind Spot Notları) ---
PLANTS = [
    {
        "id": "tb-01",
        "common_name": "Güzelavrat Otu",
        "scientific_name": "Atropa belladonna",
        "family": "Solanaceae (Patlıcangiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen Kayıt",
        "tox_verified": True,
        "tox_label": "Sağlık Rehberi Eşleşmeli",
        "regions": ["Sinop", "Trabzon", "Artvin"],
        "morphology": (
            "50–150 cm boylanabilen çok yıllık otsu bitki; çan biçimli morumsu-kahverengi çiçekler "
            "ve olgunlaştığında parlak siyah, kiraza benzeyen yuvarlak meyveler taşır."
        ),
        "distribution_tr": (
            "Karadeniz Bölgesi nemli orman açıklıkları ve gölgeli yamaçlar "
            "(Sinop-Ayancık, Trabzon-Zigana, Artvin çevresi genelleştirilmiş kayıtları; kesin konum verilmez)."
        ),
        "toxic_compounds": "Tropan alkaloitleri: atropin, skopolamin, hiyosiyamin.",
        "health_risks": (
            "İnsanlarda ve hayvanlarda antikolinerjik sendrom: göz bebeklerinde büyüme (midriyazis), "
            "ağız kuruluğu, taşikardi, halüsinasyon, deliryum ve yüksek dozlarda solunum depresyonu riski. "
            "Siyah meyvelerinin yaban mersini/kirazla karıştırılması tehlikelidir."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum & botanik referans profili | Tür teşhisi: Doğrulanmış.",
        "blindspots": [
            "Karadeniz popülasyonlarına özgü yerel alkaloit yoğunluğu ve vaka istatistiği atfı eksik (exact_toxicology_citation_pending)."
        ],
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Solanaceae).",
            "Ondokuz Mayıs Üniversitesi (OMÜ) Veteriner Fakültesi Zehirli Bitkiler Materyali (Sinop, Trabzon, Artvin notları).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi (Antikolinerjik Zehirlenmeler).",
        ],
    },
    {
        "id": "tb-02",
        "common_name": "Çöpleme",
        "scientific_name": "Helleborus orientalis",
        "family": "Ranunculaceae (Düğünçiçeğigiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen (1960 Kaydı)",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Samsun", "Trabzon", "Bolu"],
        "morphology": (
            "Kış sonu–erken ilkbaharda çiçeklenen, derimsi ve elsi parçalı yapraklara sahip çok yıllık bitki; "
            "yeşilimsi-beyaz veya pembemsi çanak yapraklı çiçekleri vardır."
        ),
        "distribution_tr": (
            "Kuzey Anadolu orman altları ve fındıklık kenarları "
            "(Samsun, Trabzon ve Bolu çevresi genelleştirilmiş kayıtları)."
        ),
        "toxic_compounds": "Kardiyak glikozitler (hellebrin, deglukohellebrin) ve protoanemonin türevleri.",
        "health_risks": (
            "Sindirim sisteminde şiddetli tahriş, bulantı, kusma, ishal ve kalp ritim bozuklukları "
            "(bradikardi, iletim blokları); taze özsuyu ciltte kontakt dermatit yapabilir. Otlak hayvanları için de toksiktir."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Tür teşhisi: Doğrulanmış (Tarihsel kayıt notlu).",
        "blindspots": [
            "Coğrafi kayıtların büyük kısmı 1960 tarihli monografa dayanmaktadır (historical_record_age_1960).",
            "Tür düzeyinde doğrudan toksikolojik kaynak eşleştirmesi eksiktir (missing_toxicology_source).",
        ],
        "references": [
            "Memleketimizde Yetişen Helleborus'lar (1960).",
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Ranunculaceae).",
            "Temel veteriner fitotoksikoloji ve kardiyak glikozit literatürü.",
        ],
    },
    {
        "id": "tb-03",
        "common_name": "Erkek Eğrelti Otu",
        "scientific_name": "Dryopteris filix-mas",
        "family": "Dryopteridaceae (Eğreltiotugiller)",
        "taxonomy_status": "İnceleme Gerekli",
        "geo_verified": False,
        "geo_label": "Doğrulama Bekliyor",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Batı Karadeniz"],
        "morphology": (
            "Rizomlu, çiçeksiz, sporla üreyen; rozet şeklinde yükselen 50–120 cm uzunluğunda teleksi yapraklara "
            "(frond) ve alt yüzeyde böbrek biçimli soruslara sahip çok yıllık bitki."
        ),
        "distribution_tr": (
            "Nemli orman altları ve dere vadileri "
            "(Batı Karadeniz genel literatür notu; alt-bölge doğrulaması bekliyor)."
        ),
        "toxic_compounds": "Floroglusinol türevleri (filisin / filisik asit) ve tiyaminaz enzimi.",
        "health_risks": (
            "Yüksek alımlarda sindirim sistemi iritasyonu, baş dönmesi, görme bozuklukları ve nöromüsküler toksisite; "
            "hayvanlarda uzun süreli tüketimde B1 vitamini eksikliği ve sinir sistemi bulguları."
        ),
        "visual_note": "Görsel Kaynak: Referans profili | Yerel kayıt ve teşhis doğrulaması bekleniyor.",
        "blindspots": [
            "Batı Karadeniz alt bölgeleri için doğrulanmış yerel flora kaydı henüz bağlanmamıştır (unverified_geography).",
            "Doğrudan toksikoloji kaynağı eksiktir (missing_toxicology_source).",
        ],
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Pteridophyta).",
            "Veteriner fitotoksikoloji kaynakları (floroglusinol ve tiyaminaz etkileri).",
        ],
    },
    {
        "id": "tb-04",
        "common_name": "Yüksük Otu",
        "scientific_name": "Digitalis ferruginea",
        "family": "Plantaginaceae (Sinirotugiller)",
        "taxonomy_status": "Alt Tür Kontrolü",
        "geo_verified": True,
        "geo_label": "Desteklenen Kayıt",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Trabzon", "Trabzon-Maçka"],
        "morphology": (
            "Dik gövdeli, uzun salkım halinde dizilmiş pas rengi–sarımsı, iç kısmı ağsı damarlı ve tüylü "
            "çan biçimli çiçeklere sahip iki veya çok yıllık otsu bitki."
        ),
        "distribution_tr": (
            "Karadeniz meraları, orman kenarları ve yol şevleri "
            "(Trabzon meraları ve Trabzon-Maçka çevresi kayıtları)."
        ),
        "toxic_compounds": "Kardiyak glikozitler (digitoksin, gitoksin, lanatozit türevleri).",
        "health_risks": (
            "Kalp kası ve iletim sistemi üzerinde doğrudan toksik etki; bulantı, görmede sarı-yeşil hale, "
            "şiddetli bradikardi ve ölümcül olabilen ventriküler aritmiler. Mera hayvanlarında akut kalp yetmezliği riski."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Alt tür düzeyinde doğrulama notlu.",
        "blindspots": [
            "Alt tür düzeyinde taksonomik netleştirme gereklidir (subspecies_check_needed).",
            "Doğrudan toksikoloji kaynağı eşleştirmesi eksiktir (missing_toxicology_source).",
        ],
        "references": [
            "Trabzon İli ve İlçelerindeki Mera Alanlarındaki Önemli Yabancı Ot Türleri (2014).",
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "Davis, P. H. (Ed.). Flora of Turkey (Digitalis).",
        ],
    },
    {
        "id": "tb-05",
        "common_name": "Tatula",
        "scientific_name": "Datura stramonium",
        "family": "Solanaceae (Patlıcangiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen (Dar Kapsam)",
        "tox_verified": True,
        "tox_label": "Sağlık Rehberi Eşleşmeli",
        "regions": ["Trabzon-Maçka"],
        "morphology": (
            "Keskin kokulu, iri ve dişli kenarlı yapraklara, beyaz veya morumsu huni biçimli büyük çiçeklere "
            "ve üzeri dikenli, dört parçaya ayrılan kapsül meyvelere sahip tek yıllık otsu bitki."
        ),
        "distribution_tr": "Tarla kenarları, boş araziler ve yerleşim çevreleri (Trabzon-Maçka flora kaydı).",
        "toxic_compounds": "Tropan alkaloitleri: hiyosiyamin, atropin, skopolamin (özellikle tohum ve yapraklarda).",
        "health_risks": (
            "Ciddi antikolinerjik zehirlenme; yüksek ateş, kızarık kuru cilt, şiddetli ajitasyon, "
            "halüsinasyonlar, nöbet ve koma gelişebilir."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Tür teşhisi: Doğrulanmış.",
        "blindspots": [
            "Mevcut taramada yalnızca Trabzon-Maçka kaydı üzerinden temsil edilmektedir; diğer Karadeniz illeri için veri eksiktir (narrow_geographic_coverage)."
        ],
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi.",
        ],
    },
    {
        "id": "tb-06",
        "common_name": "Banotu",
        "scientific_name": "Hyoscyamus niger",
        "family": "Solanaceae (Patlıcangiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen (Dar Kapsam)",
        "tox_verified": True,
        "tox_label": "Sağlık Rehberi Eşleşmeli",
        "regions": ["Trabzon-Maçka"],
        "morphology": (
            "Yapışkan tüylü, ağır kokulu gövde; kirli sarı zemin üzerine mor damarlı huni biçimli çiçekler "
            "ve kapaklı bir çömleği andıran çok tohumlu kapsül meyveler."
        ),
        "distribution_tr": "Yol kenarları, taşlık alanlar ve mera çevreleri (Trabzon-Maçka flora kaydı).",
        "toxic_compounds": "Tropan alkaloitleri: hiyosiyamin, skopolamin.",
        "health_risks": (
            "Kök veya tohumlarının yenilebilir bitkilerle karıştırılması sonucu merkezi sinir sistemi etkileri, "
            "midriyazis, taşikardi ve solunum yetmezliği."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Tür teşhisi: Doğrulanmış.",
        "blindspots": [
            "Bölgesel dağılım genişliği dar kapsamlı incelenmiştir (narrow_geographic_coverage).",
            "Tam toksikolojik atıf detayı beklemede (exact_toxicology_citation_pending).",
        ],
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "T.C. Sağlık Bakanlığı — Zehirlenmeler Tanı ve Tedavi Rehberi.",
        ],
    },
    {
        "id": "tb-07",
        "common_name": "İtüzümü",
        "scientific_name": "Solanum nigrum",
        "family": "Solanaceae (Patlıcangiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen (Dar Kapsam)",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Trabzon-Maçka"],
        "morphology": (
            "20–70 cm boyunda, beyaz yıldızsı çiçekli ve olgunlaştığında mat siyah–koyu mor renge dönen "
            "bezelye büyüklüğünde yuvarlak meyveler veren tek yıllık otsu bitki."
        ),
        "distribution_tr": "Nemli topraklar, bahçe ve yol kenarları (Trabzon-Maçka yol kenarı kaydı).",
        "toxic_compounds": "Steroidal glikoalkaloitler: solanin, kakonin (özellikle olgunlaşmamış yeşil meyvelerde yüksek).",
        "health_risks": (
            "Karın ağrısı, bulantı, kusma, ishal, baş ağrısı, uyuşukluk ve yüksek miktarlarda "
            "nörolojik/kardiyak bulgular."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Tür teşhisi: Doğrulanmış.",
        "blindspots": [
            "Tür-özel doğrudan toksikolojik kaynak eşleştirmesi eksiktir (missing_toxicology_source).",
            "Bölgesel yoğunluk verisi dar kapsamlıdır (narrow_geographic_coverage).",
        ],
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "Bitki ve gıda toksikolojisi literatürü (steroidal glikoalkaloitler).",
        ],
    },
    {
        "id": "tb-08",
        "common_name": "Yaban Yasemini / Sofur",
        "scientific_name": "Solanum dulcamara",
        "family": "Solanaceae (Patlıcangiller)",
        "taxonomy_status": "Doğrulanmış",
        "geo_verified": True,
        "geo_label": "Desteklenen (Dar Kapsam)",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Trabzon-Maçka"],
        "morphology": (
            "Odunsu tabanlı tırmanıcı gövde; mor taç yapraklı, ortası sarı konik erkek organlı çiçekler "
            "ve olgunlaştığında parlak kırmızı, oval üzümsü meyveler."
        ),
        "distribution_tr": "Dere kenarları, nemli çalılıklar ve sulak alan çevreleri (Trabzon-Maçka dere kenarı kaydı).",
        "toxic_compounds": "Steroidal glikoalkaloitler (solanin, solamargin) ve saponinler (dulkamarin).",
        "health_risks": (
            "Parlak kırmızı meyvelerinin çocuklar veya hayvanlar tarafından yenmesi sonucu bulantı, kusma, ishal, "
            "salya artışı, halsizlik ve dolaşım baskılanması."
        ),
        "visual_note": "Görsel Kaynak: Herbaryum referans profili | Tür teşhisi: Doğrulanmış.",
        "blindspots": [
            "Geniş bölgesel dağılım haritalaması eksiktir (narrow_geographic_coverage).",
            "Doğrudan toksikolojik kaynak bağlantısı eksiktir (missing_toxicology_source).",
        ],
        "references": [
            "Vascular Flora and Endemism of Ormanüstü Planning Unit (Maçka-Trabzon) (2021).",
            "Pediatrik ve veteriner bitki toksikolojisi kaynakları.",
        ],
    },
    {
        "id": "tb-09",
        "common_name": "Deniz Üzümü / Şeytançamı",
        "scientific_name": "Ephedra major",
        "family": "Ephedraceae (Denizüzümügiller)",
        "taxonomy_status": "Doğrulama Bekliyor",
        "geo_verified": True,
        "geo_label": "Genel Bölge Notu",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Karadeniz Genel"],
        "morphology": (
            "Yaprakları küçük pullara indirgenmiş, eklemli yeşil dallara sahip çalımsı açık tohumlu bitki; "
            "olgunlaştığında kırmızımsı etli braktelerle çevrili kozalakçıklar taşır."
        ),
        "distribution_tr": "Kayalık yamaçlar ve kurak mikro-iklim cepleri (Karadeniz geçiş kuşağı genel flora notu).",
        "toxic_compounds": "Sempatomimetik alkaloitler: efedrin, psödoefedrin.",
        "health_risks": (
            "Merkezi sinir sistemi ve kardiyovasküler sistem uyarımı; hipertansiyon, çarpıntı, aritmi, "
            "titreme ve yüksek dozlarda ciddi kardiyovasküler olay riski."
        ),
        "visual_note": "Görsel Kaynak: Referans profili | Alt-bölge ve yerel ad doğrulaması bekleniyor.",
        "blindspots": [
            "Karadeniz alt-bölge kayıtları ve yerel halk adı eşleşmeleri ek doğrulama gerektirir (geography_verification_pending).",
            "Doğrudan toksikoloji kaynağı eksiktir (missing_toxicology_source).",
        ],
        "references": [
            "Flora Anatolica / Türkiye Ephedra bölgesel yayılış notları.",
            "Farmakognozi ve sempatomimetik alkaloit toksikolojisi literatürü.",
        ],
    },
    {
        "id": "tb-10",
        "common_name": "Kara Ardıç",
        "scientific_name": "Juniperus sabina",
        "family": "Cupressaceae (Servigiller)",
        "taxonomy_status": "İnceleme Gerekli",
        "geo_verified": False,
        "geo_label": "Doğrulama Bekliyor",
        "tox_verified": False,
        "tox_label": "Toksikoloji Kaynağı Eksik",
        "regions": ["Batı Karadeniz"],
        "morphology": (
            "Yere yatık veya alçak yayılıcı çalı formunda, ezildiğinde keskin ve rahatsız edici koku yayan "
            "pulsu yapraklı, koyu mavi-siyah üzümsü kozalaklı herdemyeşil bitki."
        ),
        "distribution_tr": (
            "Yüksek kesimler ve kayalık yamaçlar "
            "(Batı Karadeniz genel literatür notu; saha kaydı doğrulaması bekliyor)."
        ),
        "toxic_compounds": "Uçucu yağ bileşenleri (sabinol, sabinil asetat) ve podofillotoksin türevleri.",
        "health_risks": (
            "Şiddetli gastrointestinal iritasyon, böbrek hasarı (hematüri, nefrit), merkezi sinir sistemi "
            "konvülsiyonları ve gebelerde düşük riski; otlayan hayvanlarda ağır zehirlenme."
        ),
        "visual_note": "Görsel Kaynak: Referans profili | Batı Karadeniz saha kaydı doğrulaması bekleniyor.",
        "blindspots": [
            "Batı Karadeniz özelinde güncel herbaryum/saha kaydı henüz doğrulanmamıştır (unverified_geography).",
            "Toksikoloji kaynağı ve taksonomi kontrolü tamamlanmamıştır (missing_toxicology_source).",
        ],
        "references": [
            "Davis, P. H. (Ed.). Flora of Turkey and the East Aegean Islands (Cupressaceae).",
            "Veteriner ve tıbbi toksikoloji kaynakları (sabinil asetat uçucu yağı).",
        ],
    },
]

# --- ÜST BAŞLIK & ACİL UYARI ---
st.title("🌿 MaPlant — Toxic Blindspot")
st.caption("Karadeniz Zehirli Flora Dağılımı, Bilimsel Veri Boşlukları (Blind Spot) ve Güvenlik Rehberi")
st.warning(
    "**Zehirlenme Şüphesi mi Var?** Belirti beklemeden Türkiye'de **114 Ulusal Zehir Danışma Merkezi (UZEM)** "
    "veya acil durumlarda **112** ile iletişime geçin. Uzman tavsiyesi olmadan kusturmayın veya müdahale etmeyin."
)

# --- 4 SEKMELİ YAPI ---
tab_map, tab_catalog, tab_analysis, tab_safety = st.tabs([
    "🗺️ Harita (Bölgesel Kapsam)",
    "📖 Bitki Kataloğu",
    "📊 Bilimsel Analiz (Blind Spot)",
    "🚨 Güvenlik Rehberi",
])

# 1. HARİTA / BÖLGESEL KAPSAMLAMA SEKMESİ
with tab_map:
    st.subheader("Genelleştirilmiş Bölgesel Kapsam ve Blind Spot Görünümü")
    st.info(
        "Etik ve güvenlik ilkeleri gereği kesin koordinat veya nokta konum paylaşılmaz; "
        "dağılım yalnızca genelleştirilmiş bölge/alt-bölge düzeyinde ve veri boşluğu vurgusuyla sunulur."
    )

    col_left, col_right = st.columns([1.1, 1.9])
    with col_left:
        query = st.text_input("Tür veya familya ara", placeholder="Örn: Güzelavrat, Atropa, Solanaceae...")
        filter_opt = st.selectbox(
            "Duruma göre filtrele",
            [
                "Tümü (10)",
                "Coğrafi Kaydı Desteklenenler (8)",
                "Coğrafi Doğrulama Bekleyenler (2)",
                "Toksikoloji Kaynağı Eksik Olanlar (7)",
            ],
        )

        filtered = []
        for p in PLANTS:
            q_match = (
                not query.strip()
                or query.lower() in p["common_name"].lower()
                or query.lower() in p["scientific_name"].lower()
                or query.lower() in p["family"].lower()
            )
            if not q_match:
                continue
            if filter_opt.startswith("Coğrafi Kaydı Desteklenenler") and not p["geo_verified"]:
                continue
            if filter_opt.startswith("Coğrafi Doğrulama Bekleyenler") and p["geo_verified"]:
                continue
            if filter_opt.startswith("Toksikoloji Kaynağı Eksik") and p["tox_verified"]:
                continue
            filtered.append(p)

        if not filtered:
            st.warning("Filtreye uygun tür bulunamadı.")
            selected = PLANTS[0]
        else:
            options = {f"{p['common_name']} ({p['scientific_name']})": p for p in filtered}
            chosen_label = st.radio("Bir tür seçin", list(options.keys()))
            selected = options[chosen_label]

    with col_right:
        st.markdown(f"### {selected['common_name']} — *{selected['scientific_name']}*")
        st.write(f"**Familya:** {selected['family']}")
        st.write(f"**Genelleştirilmiş Bölge / Kayıt Kapsamı:** {', '.join(selected['regions'])}")
        st.write(f"**Türkiye'deki Yayılış Özeti:** {selected['distribution_tr']}")
        st.write(f"**Coğrafi Durum:** {selected['geo_label']} | **Toksikoloji Durumu:** {selected['tox_label']}")
        st.markdown("**Tespit Edilen Blind Spot(lar):**")
        for b in selected["blindspots"]:
            st.write(f"- {b}")

        # Bölge bazlı özet tablo
        st.markdown("#### Bölge Etiketlerine Göre Pilot Tür Sayıları")
        region_counts = {}
        for p in PLANTS:
            for r in p["regions"]:
                region_counts[r] = region_counts.get(r, 0) + 1
        st.dataframe(
            [{"Genelleştirilmiş Bölge / Kayıt Alanı": k, "İlişkili Tür Sayısı": v} for k, v in region_counts.items()],
            use_container_width=True,
            hide_index=True,
        )

# 2. BİTKİ KATALOĞU SEKMESİ
with tab_catalog:
    st.subheader("Zehirli Bitki Kataloğu (10 Pilot Tür)")
    st.write(
        "Her tür için morfolojik özellikler, Türkiye'deki genelleştirilmiş yayılışı, toksik bileşenler, "
        "insan/hayvan sağlığı riskleri, görsel/teşhis notu, blind spot uyarıları ve bilimsel kaynakçalar yer alır."
    )

    for p in PLANTS:
        with st.expander(f"**{p['common_name']}** (*{p['scientific_name']}*) — {p['family']}"):
            c1, c2 = st.columns(2)
            with c1:
                st.write(f"**Türkçe ve Bilimsel Ad:** {p['common_name']} (*{p['scientific_name']}*)")
                st.write(f"**Familya:** {p['family']}")
                st.write(f"**Tür Teşhisi / Taksonomi Durumu:** {p['taxonomy_status']}")
                st.write(f"**Görsel ve Teşhis Notu:** {p['visual_note']}")
                st.write(f"**Fiziksel ve Ayırt Edici Özellikler:** {p['morphology']}")
            with c2:
                st.write(f"**Türkiye'deki Coğrafi Yayılışı:** {p['distribution_tr']}")
                st.write(f"**Bilinen Toksik Bileşenler:** {p['toxic_compounds']}")
                st.write(f"**İnsan ve Hayvan Sağlığı Riskleri:** {p['health_risks']}")
                st.markdown("**Blind Spot & Veri Eksikleri:**")
                for b in p["blindspots"]:
                    st.write(f"- {b}")

            st.markdown("**Bilimsel Kaynaklar ve Referanslar:**")
            for ref in p["references"]:
                st.write(f"- {ref}")

# 3. BİLİMSEL ANALİZ SEKMESİ
with tab_analysis:
    st.subheader("Bilimsel Veri Kapsamı ve Blind Spot Analizi")

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Toplam Pilot Tür", "10")
    k2.metric("Coğrafi Kaydı Desteklenen", "8 / 10")
    k3.metric("Toksikoloji Kaynağı Eksik", "7 / 10")
    k4.metric("Blind Spot Bayraklı Tür", "10 / 10")

    st.markdown("### Doğrulama Boyutlarına Göre Kapsam Oranları")
    st.write("**Taksonomik Netlik (7/10 — %70)**")
    st.progress(0.70)
    st.write("**Coğrafi Kayıt Desteği (8/10 — %80)**")
    st.progress(0.80)
    st.write("**Sağlık Rehberi / Toksikoloji Eşleşmesi (3/10 — %30)**")
    st.progress(0.30)
    st.write("**Çok İlli Geniş Bölge Temsili (4/10 — %40)**")
    st.progress(0.40)

    st.markdown("### Tür Bazlı Karşılaştırma Tablosu")
    rows = [
        {
            "Tür": f"{p['common_name']} ({p['scientific_name']})",
            "Familya": p["family"],
            "Taksonomi": p["taxonomy_status"],
            "Coğrafya": p["geo_label"],
            "Toksikoloji": p["tox_label"],
            "Blind Spot Özeti": " | ".join(p["blindspots"]),
        }
        for p in PLANTS
    ]
    st.dataframe(rows, use_container_width=True, hide_index=True)

# 4. GÜVENLİK REHBERİ SEKMESİ
with tab_safety:
    st.subheader("Zehirlenme Durumunda Yapılması Gerekenler")
    st.caption(
        "Bu bölüm tıbbi tanı veya tedavi sunmaz; yalnızca olası temas veya tüketim durumlarında "
        "kullanıcıları güvenli ve resmi yardım kaynaklarına yönlendirmek amacıyla hazırlanmıştır."
    )

    h1, h2 = st.columns(2)
    with h1:
        st.error("### ☎️ 114 — Ulusal Zehir Danışma Merkezi (UZEM)\nT.C. Sağlık Bakanlığı bünyesinde **7/24 ücretsiz** zehirlenme danışma hattı. Şüpheli durumlarda belirti beklemeden arayın.")
    with h2:
        st.warning("### 🚑 112 — Acil Çağrı Merkezi\nBilinç kaybı, nefes darlığı, nöbet, çarpıntı, şiddetli kusma veya hızlı kötüleşme halinde derhal 112'yi arayın.")

    s1, s2 = st.columns(2)
    with s1:
        st.markdown("### Yapılması Gereken Adımlar")
        st.write("1. **Belirti beklemeyin:** Bazı bitki toksinlerinin etkileri geç ortaya çıkabilir; şüphe anında 114 veya 112 ile iletişime geçin.")
        st.write("2. **Teması sonlandırın:** Ağızdaki bitki parçalarını dikkatle çıkarın; cilt veya göz temasında bol temiz suyla yıkayın.")
        st.write("3. **Bitki örneği/fotoğrafı saklayın:** Sağlık ekiplerinin doğru değerlendirme yapabilmesi için bitkinin fotoğrafını çekin veya güvenli şekilde yanınıza alın.")
        st.write("4. **Ayrıntı paylaşın:** Bitkinin hangi kısmının, ne kadar ve ne zaman alındığını sağlık görevlilerine aktarın.")

    with s2:
        st.markdown("### Kesinlikle Kaçınılması Gerekenler")
        st.write("- **Uzman tavsiyesi olmadan kusturmayın:** Bilinçsiz kusturma solunum yoluna kaçma ve tahriş riskini artırır.")
        st.write("- **Süt, yoğurt, tuzlu su veya karışım içirmeyin:** Uzman onayı olmadan verilen sıvı/yiyecekler durumu ağırlaştırabilir.")
        st.write("- **Yabani meyveleri rastgele tüketmeyin:** *Atropa belladonna* veya *Solanum dulcamara* meyveleri yenilebilir meyvelerle kolayca karıştırılabilir.")

    st.markdown("**Güvenlik Rehberi Kaynakları:** T.C. Sağlık Bakanlığı Ulusal Zehir Danışma Merkezi (UZEM - 114), 112 Acil Çağrı Merkezi ve T.C. Sağlık Bakanlığı Zehirlenmeler Tanı ve Tedavi Rehberi genel ilkeleri.")
