import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ============================================================
# CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SmartCity Insights Cameroun",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CSS PREMIUM — Afro-moderne
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Variables ── */
:root {
  --vert:      #1B6B3A;
  --vert-clair:#2ECC71;
  --rouge:     #C0392B;
  --jaune:     #F39C12;
  --jaune-pale:#FFF3CD;
  --dark:      #0D1B14;
  --dark2:     #122A1C;
  --card:      rgba(255,255,255,0.06);
  --border:    rgba(255,255,255,0.10);
  --text:      #F0F4F1;
  --text-muted:#9DB8A4;
}

/* ── Reset global ── */
html, body, [class*="css"] {
  font-family: 'DM Sans', sans-serif !important;
  color: var(--text) !important;
}

/* ── Fond principal animé ── */
.stApp {
  background: linear-gradient(135deg, #0D1B14 0%, #122A1C 40%, #0A1A10 100%) !important;
  background-attachment: fixed !important;
}

/* Texture subtile */
.stApp::before {
  content: '';
  position: fixed;
  inset: 0;
  background-image:
    radial-gradient(ellipse at 20% 20%, rgba(27,107,58,0.18) 0%, transparent 60%),
    radial-gradient(ellipse at 80% 80%, rgba(192,57,43,0.10) 0%, transparent 60%),
    radial-gradient(ellipse at 60% 10%, rgba(243,156,18,0.08) 0%, transparent 50%);
  pointer-events: none;
  z-index: 0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #0A1F12 0%, #0D2618 100%) !important;
  border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] * {
  color: var(--text) !important;
}

/* ── Titres ── */
h1, h2, h3 {
  font-family: 'Syne', sans-serif !important;
  letter-spacing: -0.02em !important;
}

h1 { font-size: 2.6rem !important; font-weight: 800 !important; }
h2 { font-size: 1.8rem !important; font-weight: 700 !important; }
h3 { font-size: 1.3rem !important; font-weight: 600 !important; }

/* ── Cartes métriques ── */
[data-testid="metric-container"] {
  background: var(--card) !important;
  border: 1px solid var(--border) !important;
  border-radius: 16px !important;
  padding: 1.2rem 1.5rem !important;
  backdrop-filter: blur(12px) !important;
  transition: transform 0.2s, box-shadow 0.2s !important;
}

[data-testid="metric-container"]:hover {
  transform: translateY(-3px) !important;
  box-shadow: 0 8px 32px rgba(27,107,58,0.25) !important;
}

[data-testid="stMetricValue"] {
  font-family: 'Syne', sans-serif !important;
  font-size: 1.9rem !important;
  font-weight: 800 !important;
  color: var(--vert-clair) !important;
}

[data-testid="stMetricLabel"] {
  color: var(--text-muted) !important;
  font-size: 0.8rem !important;
  text-transform: uppercase !important;
  letter-spacing: 0.08em !important;
}

/* ── Formulaire ── */
.stForm {
  background: var(--card) !important;
  border: 1px solid var(--border) !important;
  border-radius: 20px !important;
  padding: 2rem !important;
  backdrop-filter: blur(16px) !important;
}

/* ── Inputs ── */
.stSelectbox > div > div,
.stNumberInput > div > div > input,
.stTextInput > div > div > input {
  background: rgba(255,255,255,0.07) !important;
  border: 1px solid var(--border) !important;
  border-radius: 10px !important;
  color: var(--text) !important;
  font-family: 'DM Sans', sans-serif !important;
}

/* ── Sliders ── */
.stSlider > div > div > div > div {
  background: var(--vert) !important;
}

/* ── Bouton principal ── */
.stFormSubmitButton > button,
button[kind="primary"] {
  background: linear-gradient(135deg, var(--vert) 0%, var(--vert-clair) 100%) !important;
  color: white !important;
  border: none !important;
  border-radius: 12px !important;
  font-family: 'Syne', sans-serif !important;
  font-weight: 700 !important;
  font-size: 1rem !important;
  padding: 0.75rem 2rem !important;
  letter-spacing: 0.04em !important;
  transition: all 0.3s ease !important;
  box-shadow: 0 4px 20px rgba(46,204,113,0.3) !important;
}

.stFormSubmitButton > button:hover,
button[kind="primary"]:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 30px rgba(46,204,113,0.5) !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
  background: var(--card) !important;
  border-radius: 16px !important;
  border: 1px solid var(--border) !important;
  overflow: hidden !important;
}

/* ── Alerts ── */
.stSuccess {
  background: rgba(46,204,113,0.15) !important;
  border: 1px solid rgba(46,204,113,0.4) !important;
  border-radius: 12px !important;
}

.stInfo {
  background: rgba(243,156,18,0.12) !important;
  border: 1px solid rgba(243,156,18,0.3) !important;
  border-radius: 12px !important;
}

.stWarning {
  background: rgba(192,57,43,0.12) !important;
  border: 1px solid rgba(192,57,43,0.3) !important;
  border-radius: 12px !important;
}

/* ── Divider ── */
hr {
  border-color: var(--border) !important;
  margin: 1.5rem 0 !important;
}

/* ── Radio sidebar ── */
.stRadio label {
  font-family: 'DM Sans', sans-serif !important;
  font-size: 0.95rem !important;
  padding: 0.4rem 0 !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab"] {
  font-family: 'Syne', sans-serif !important;
  font-weight: 600 !important;
  color: var(--text-muted) !important;
}

.stTabs [aria-selected="true"] {
  color: var(--vert-clair) !important;
  border-bottom: 2px solid var(--vert-clair) !important;
}

/* ── Hero card ── */
.hero-card {
  background: linear-gradient(135deg, rgba(27,107,58,0.35) 0%, rgba(13,27,20,0.6) 100%);
  border: 1px solid rgba(46,204,113,0.2);
  border-radius: 24px;
  padding: 3rem 3.5rem;
  backdrop-filter: blur(20px);
  position: relative;
  overflow: hidden;
  margin-bottom: 2rem;
}

.hero-card::before {
  content: '';
  position: absolute;
  top: -60px; right: -60px;
  width: 220px; height: 220px;
  background: radial-gradient(circle, rgba(243,156,18,0.15) 0%, transparent 70%);
  border-radius: 50%;
}

.hero-card::after {
  content: '';
  position: absolute;
  bottom: -40px; left: -40px;
  width: 160px; height: 160px;
  background: radial-gradient(circle, rgba(192,57,43,0.12) 0%, transparent 70%);
  border-radius: 50%;
}

.hero-title {
  font-family: 'Syne', sans-serif;
  font-size: 3rem;
  font-weight: 800;
  letter-spacing: -0.03em;
  color: #ffffff;
  line-height: 1.1;
  margin-bottom: 0.5rem;
}

.hero-sub {
  font-family: 'DM Sans', sans-serif;
  font-size: 1.1rem;
  color: rgba(255,255,255,0.65);
  font-weight: 300;
  margin-bottom: 1.5rem;
}

.hero-badge {
  display: inline-block;
  background: rgba(46,204,113,0.2);
  border: 1px solid rgba(46,204,113,0.4);
  border-radius: 100px;
  padding: 0.3rem 1rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--vert-clair);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-right: 0.5rem;
  margin-bottom: 0.5rem;
}

/* ── Feature cards ── */
.feature-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 1.8rem;
  backdrop-filter: blur(12px);
  transition: all 0.3s ease;
  height: 100%;
  position: relative;
  overflow: hidden;
}

.feature-card:hover {
  border-color: rgba(46,204,113,0.3);
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(27,107,58,0.2);
}

.feature-icon {
  font-size: 2.2rem;
  margin-bottom: 1rem;
  display: block;
}

.feature-title {
  font-family: 'Syne', sans-serif;
  font-size: 1.05rem;
  font-weight: 700;
  color: #ffffff;
  margin-bottom: 0.5rem;
}

.feature-desc {
  font-size: 0.88rem;
  color: var(--text-muted);
  line-height: 1.6;
}

/* ── City image card ── */
.city-img-wrapper {
  border-radius: 16px;
  overflow: hidden;
  position: relative;
  margin-bottom: 1rem;
}

.city-img-wrapper img {
  width: 100%;
  height: 180px;
  object-fit: cover;
  display: block;
  transition: transform 0.4s ease;
}

.city-img-wrapper:hover img {
  transform: scale(1.04);
}

.city-overlay {
  position: absolute;
  bottom: 0; left: 0; right: 0;
  background: linear-gradient(transparent, rgba(0,0,0,0.75));
  padding: 1rem 1.2rem 0.8rem;
  color: white;
  font-family: 'Syne', sans-serif;
  font-weight: 700;
  font-size: 1rem;
}

/* ── Section headers ── */
.section-header {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.section-line {
  flex: 1;
  height: 1px;
  background: linear-gradient(90deg, rgba(46,204,113,0.4), transparent);
}

.section-label {
  font-family: 'Syne', sans-serif;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--vert-clair);
}

/* ── Footer ── */
.footer-bar {
  text-align: center;
  padding: 1.5rem;
  color: var(--text-muted);
  font-size: 0.78rem;
  border-top: 1px solid var(--border);
  margin-top: 3rem;
  letter-spacing: 0.04em;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--dark2); }
::-webkit-scrollbar-thumb {
  background: var(--vert);
  border-radius: 3px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# CONSTANTES
# ============================================================

CSV_PATH = "data/donnees.csv"

COLONNES = [
    "date_heure", "ville", "zone", "prix_transport",
    "duree_trajet", "depenses_journalieres", "operateur_reseau",
    "qualite_reseau", "niveau_stress", "satisfaction"
]

# Images Unsplash pour les villes (libres de droits)
VILLES_IMAGES = {
    "Yaoundé":     "https://images.unsplash.com/photo-1600430190263-9a9e987e4d45?w=600&q=80",
    "Douala":      "https://images.unsplash.com/photo-1577948000111-9c970dfe3743?w=600&q=80",
    "Bafoussam":   "https://images.unsplash.com/photo-1547471080-7cc2caa01a7e?w=600&q=80",
    "Garoua":      "https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?w=600&q=80",
    "Bamenda":     "https://images.unsplash.com/photo-1501854140801-50d01698950b?w=600&q=80",
    "Maroua":      "https://images.unsplash.com/photo-1509316785289-025f5b846b35?w=600&q=80",
    "Ngaoundéré":  "https://images.unsplash.com/photo-1504701954957-2010ec3bcec1?w=600&q=80",
    "Autre":       "https://images.unsplash.com/photo-1518837695005-2083093ee35b?w=600&q=80",
}

# ============================================================
# FONCTIONS
# ============================================================

def charger_donnees():
    if os.path.exists(CSV_PATH):
        return pd.read_csv(CSV_PATH)
    return pd.DataFrame(columns=COLONNES)

def sauvegarder_donnee(nouvelle_ligne):
    df_existant = charger_donnees()
    nouvelle_df = pd.DataFrame([nouvelle_ligne])
    df_final = pd.concat([df_existant, nouvelle_df], ignore_index=True)
    df_final.to_csv(CSV_PATH, index=False)

def section_header(label):
    st.markdown(f"""
    <div class="section-header">
        <span class="section-label">{label}</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 1.2rem 0 0.5rem;">
        <img src="https://upload.wikimedia.org/wikipedia/commons/4/4f/Flag_of_Cameroon.svg"
             width="56" style="border-radius:8px; box-shadow:0 4px 16px rgba(0,0,0,0.4);">
        <div style="font-family:'Syne',sans-serif; font-size:1.15rem; font-weight:800;
                    color:#ffffff; margin-top:0.8rem; letter-spacing:-0.01em;">
            SmartCity Insights
        </div>
        <div style="font-size:0.72rem; color:#9DB8A4; letter-spacing:0.08em;
                    text-transform:uppercase; margin-top:0.2rem;">
            Cameroun · v1.0
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "",
        [
            "🏠  Accueil",
            "📝  Collecte de données",
            "📊  Analyse descriptive",
            "🔬  Analyse avancée",
            "📈  Dashboard",
        ],
        label_visibility="collapsed"
    )

    st.divider()

    df_side = charger_donnees()
    n = len(df_side)

    st.markdown(f"""
    <div style="background:rgba(46,204,113,0.08); border:1px solid rgba(46,204,113,0.2);
                border-radius:12px; padding:1rem; margin-bottom:0.5rem;">
        <div style="font-size:0.7rem; color:#9DB8A4; text-transform:uppercase;
                    letter-spacing:0.08em; margin-bottom:0.4rem;">Base de données</div>
        <div style="font-family:'Syne',sans-serif; font-size:1.6rem;
                    font-weight:800; color:#2ECC71;">{n}</div>
        <div style="font-size:0.78rem; color:#9DB8A4;">entrée{"s" if n>1 else ""} collectée{"s" if n>1 else ""}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-size:0.7rem; color:#9DB8A4; text-align:center;
                margin-top:1.5rem; line-height:1.6;">
        Projet INF 232 EC2<br>
        <span style="color:#2ECC71;">Université de Yaoundé I</span><br>
        © 2025
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# PAGE : ACCUEIL
# ============================================================

if page == "🏠  Accueil":

    # Hero
    st.markdown("""
    <div class="hero-card">
        <div class="hero-title">SmartCity<br>Insights 🇨🇲</div>
        <div class="hero-sub">Analyse intelligente de la vie urbaine au Cameroun</div>
        <span class="hero-badge">Transport</span>
        <span class="hero-badge">Réseau Mobile</span>
        <span class="hero-badge">Bien-être</span>
        <span class="hero-badge">Dépenses</span>
    </div>
    """, unsafe_allow_html=True)

    # Métriques
    df = charger_donnees()
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📋 Entrées", len(df))
    with col2:
        st.metric("🏙️ Villes", df["ville"].nunique() if len(df) > 0 else 0)
    with col3:
        st.metric("💸 Dépenses moy.",
                  f"{df['depenses_journalieres'].mean():,.0f} F" if len(df) > 0 else "—")
    with col4:
        st.metric("😊 Satisfaction",
                  f"{df['satisfaction'].mean():.1f} / 5" if len(df) > 0 else "—")

    st.markdown("<br>", unsafe_allow_html=True)

    # Features
    section_header("Ce que tu peux faire")
    c1, c2, c3, c4 = st.columns(4)
    features = [
        ("📝", "Collecte", "Formulaire intelligent de saisie des données urbaines quotidiennes."),
        ("📊", "Descriptive", "Statistiques, histogrammes et graphiques interactifs Plotly."),
        ("🔬", "Avancée", "Corrélation, clustering K-means et régression linéaire."),
        ("📈", "Dashboard", "Vue d'ensemble filtrée avec résumé automatique."),
    ]
    for col, (icon, title, desc) in zip([c1, c2, c3, c4], features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <span class="feature-icon">{icon}</span>
                <div class="feature-title">{title}</div>
                <div class="feature-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Villes en images
    section_header("Villes couvertes")
    villes_show = ["Yaoundé", "Douala", "Bafoussam", "Garoua"]
    cols = st.columns(4)
    for col, ville in zip(cols, villes_show):
        with col:
            st.markdown(f"""
            <div class="city-img-wrapper">
                <img src="{VILLES_IMAGES[ville]}" alt="{ville}">
                <div class="city-overlay">{ville}</div>
            </div>
            """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div class="footer-bar">
        SmartCity Insights Cameroun · Projet académique INF 232 EC2 · Université de Yaoundé I · 2025
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# PAGE : COLLECTE DE DONNÉES
# ============================================================

elif page == "📝  Collecte de données":

    st.markdown("""
    <div style="margin-bottom:2rem;">
        <h1 style="font-family:'Syne',sans-serif; font-weight:800; font-size:2.2rem;
                   color:#ffffff; margin-bottom:0.3rem;">
            📝 Collecte de données
        </h1>
        <p style="color:#9DB8A4; font-size:1rem; font-weight:300;">
            Remplis ce formulaire avec tes observations du jour.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Image de la ville sélectionnée (dynamique)
    ville_preview = st.selectbox(
        "🏙️ Commence par choisir ta ville",
        list(VILLES_IMAGES.keys()),
        key="ville_preview"
    )

    st.markdown(f"""
    <div class="city-img-wrapper" style="height:200px; margin-bottom:1.5rem;">
        <img src="{VILLES_IMAGES[ville_preview]}"
             style="width:100%; height:200px; object-fit:cover; border-radius:16px;">
        <div class="city-overlay" style="font-size:1.4rem;">{ville_preview} 📍</div>
    </div>
    """, unsafe_allow_html=True)

    with st.form("formulaire_collecte", clear_on_submit=True):

        section_header("Localisation")
        col1, col2 = st.columns(2)
        with col1:
            ville = st.selectbox("🏙️ Ville", list(VILLES_IMAGES.keys()), key="ville_form")
        with col2:
            zone = st.selectbox("📍 Type de zone",
                ["Centre-ville", "Périphérie", "Zone résidentielle",
                 "Zone commerciale", "Zone industrielle"])

        section_header("Transport")
        col3, col4 = st.columns(2)
        with col3:
            prix_transport = st.number_input(
                "💰 Prix transport (FCFA/jour)",
                min_value=0, max_value=10000, value=500, step=50)
        with col4:
            duree_trajet = st.number_input(
                "⏱️ Durée trajet (min/jour)",
                min_value=0, max_value=300, value=30, step=5)

        section_header("Dépenses")
        depenses = st.number_input(
            "💵 Dépenses journalières totales (FCFA)",
            min_value=0, max_value=100000, value=3000, step=100,
            help="Nourriture + transport + autres")

        section_header("Réseau mobile")
        col5, col6 = st.columns(2)
        with col5:
            operateur = st.selectbox("📱 Opérateur", ["MTN", "Orange", "Camtel"])
        with col6:
            qualite_reseau = st.slider(
                "📶 Qualité réseau", 1, 5, 3,
                help="1 = Très mauvais · 5 = Excellent")

        section_header("Bien-être")
        col7, col8 = st.columns(2)
        with col7:
            stress = st.slider("😤 Niveau de stress", 1, 5, 3,
                               help="1 = Très détendu · 5 = Très stressé")
        with col8:
            satisfaction = st.slider("😊 Satisfaction générale", 1, 5, 3,
                                     help="1 = Insatisfait · 5 = Très satisfait")

        st.markdown("<br>", unsafe_allow_html=True)
        soumettre = st.form_submit_button(
            "✅ Enregistrer mes données",
            use_container_width=True,
            type="primary"
        )

    if soumettre:
        nouvelle_entree = {
            "date_heure":            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ville":                 ville,
            "zone":                  zone,
            "prix_transport":        prix_transport,
            "duree_trajet":          duree_trajet,
            "depenses_journalieres": depenses,
            "operateur_reseau":      operateur,
            "qualite_reseau":        qualite_reseau,
            "niveau_stress":         stress,
            "satisfaction":          satisfaction
        }
        sauvegarder_donnee(nouvelle_entree)
        st.success("🎉 Données enregistrées avec succès !")
        st.balloons()
        st.json(nouvelle_entree)

    st.divider()
    section_header("Données collectées")
    df = charger_donnees()
    if len(df) > 0:
        st.dataframe(df, use_container_width=True, height=280)
        st.caption(f"📂 {len(df)} entrée(s) · Fichier : data/donnees.csv")
    else:
        st.info("💡 Aucune donnée pour l'instant. Sois le premier à soumettre !")

# ============================================================
# PAGES PLACEHOLDER (remplies aux prochaines étapes)
# ============================================================

elif page == "📊  Analyse descriptive":

    import plotly.express as px

    st.markdown("""
    <div style="margin-bottom:2rem;">
        <h1 style="font-family:'Syne',sans-serif; font-weight:800; font-size:2.2rem;
                   color:#ffffff; margin-bottom:0.3rem;">
            📊 Analyse descriptive
        </h1>
        <p style="color:#9DB8A4; font-size:1rem; font-weight:300;">
            Exploration statistique des données collectées.
        </p>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if len(df) < 2:
        st.warning("⚠️ Pas assez de données. Ajoute au moins 2 entrées dans le formulaire.")
        st.stop()

    # ── Métriques principales ──────────────────────────────────
    section_header("Indicateurs clés")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("💸 Dépenses moy.",
                  f"{df['depenses_journalieres'].mean():,.0f} FCFA")
    with c2:
        st.metric("😤 Stress moyen",
                  f"{df['niveau_stress'].mean():.1f} / 5")
    with c3:
        st.metric("📶 Qualité réseau",
                  f"{df['qualite_reseau'].mean():.1f} / 5")
    with c4:
        st.metric("😊 Satisfaction",
                  f"{df['satisfaction'].mean():.1f} / 5")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Tableau statistiques détaillées ───────────────────────
    section_header("Statistiques détaillées")

    colonnes_num = [
        "prix_transport", "duree_trajet", "depenses_journalieres",
        "qualite_reseau", "niveau_stress", "satisfaction"
    ]
    stats = df[colonnes_num].describe().round(2)
    stats.columns = [
        "Transport (FCFA)", "Durée (min)", "Dépenses (FCFA)",
        "Qualité réseau", "Stress", "Satisfaction"
    ]
    stats.index = [
        "Nombre", "Moyenne", "Écart-type",
        "Minimum", "25%", "Médiane", "75%", "Maximum"
    ]

    st.dataframe(stats, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Histogrammes interactifs ───────────────────────────────
    section_header("Distribution des variables")

    mapping_vars = {
        "Dépenses journalières": "depenses_journalieres",
        "Prix du transport":     "prix_transport",
        "Durée du trajet":       "duree_trajet",
        "Niveau de stress":      "niveau_stress",
        "Qualité réseau":        "qualite_reseau",
        "Satisfaction":          "satisfaction"
    }

    var_choisie = st.selectbox("Choisis une variable :", list(mapping_vars.keys()))
    col_choisie = mapping_vars[var_choisie]

    fig_histo = px.histogram(
        df, x=col_choisie, color="ville",
        title=f"Distribution — {var_choisie}",
        labels={col_choisie: var_choisie},
        nbins=15, barmode="overlay", opacity=0.78,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_histo.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#F0F4F1", family="DM Sans"),
        title_font=dict(family="Syne", size=16, color="#ffffff"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
    )
    st.plotly_chart(fig_histo, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Comparaison par ville ──────────────────────────────────
    section_header("Comparaison par ville")

    col_g, col_d = st.columns(2)

    with col_g:
        dep_ville = df.groupby("ville")["depenses_journalieres"].mean().reset_index()
        fig_dep = px.bar(
            dep_ville, x="ville", y="depenses_journalieres",
            title="💸 Dépenses moyennes par ville",
            labels={"ville": "Ville", "depenses_journalieres": "Dépenses (FCFA)"},
            color="ville",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_dep.update_layout(
            showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_dep, use_container_width=True)

    with col_d:
        stress_ville = df.groupby("ville")["niveau_stress"].mean().reset_index()
        fig_stress = px.bar(
            stress_ville, x="ville", y="niveau_stress",
            title="😤 Stress moyen par ville",
            labels={"ville": "Ville", "niveau_stress": "Stress"},
            color="ville",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_stress.update_layout(
            showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_stress, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Opérateurs réseau ──────────────────────────────────────
    section_header("Répartition des opérateurs réseau")

    col_pie, col_box = st.columns(2)

    with col_pie:
        ops = df["operateur_reseau"].value_counts().reset_index()
        ops.columns = ["Opérateur", "Nombre"]
        fig_pie = px.pie(
            ops, names="Opérateur", values="Nombre",
            title="📱 Part des opérateurs",
            color_discrete_sequence=["#FFCC00", "#FF6600", "#0066CC"]
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)")
        )
        fig_pie.update_traces(textfont_color="#ffffff")
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_box:
        fig_box = px.box(
            df, x="operateur_reseau", y="qualite_reseau",
            color="operateur_reseau",
            title="📶 Qualité réseau par opérateur",
            labels={"operateur_reseau": "Opérateur", "qualite_reseau": "Qualité (1-5)"},
            color_discrete_sequence=["#FFCC00", "#FF6600", "#0066CC"]
        )
        fig_box.update_layout(
            showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_box, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Heatmap de corrélation ─────────────────────────────────
    section_header("Carte de corrélation")

    corr = df[colonnes_num].corr().round(2)
    fig_heat = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        title="🔥 Corrélation entre toutes les variables",
        zmin=-1, zmax=1
    )
    fig_heat.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#F0F4F1", family="DM Sans"),
        title_font=dict(family="Syne", size=16, color="#ffffff"),
        coloraxis_colorbar=dict(tickfont=dict(color="#F0F4F1"))
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    st.markdown("""
    <div style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                border-radius:14px; padding:1.2rem 1.5rem; margin-top:0.5rem;">
        <div style="font-family:'Syne',sans-serif; font-weight:700;
                    color:#ffffff; margin-bottom:0.6rem;">📖 Comment lire cette carte</div>
        <div style="font-size:0.88rem; color:#9DB8A4; line-height:1.8;">
            🔴 <b style="color:#fff;">Proche de +1</b> → Les deux variables augmentent ensemble<br>
            🔵 <b style="color:#fff;">Proche de -1</b> → Quand l'une monte, l'autre descend<br>
            ⚪ <b style="color:#fff;">Proche de 0</b> → Pas de relation entre les variables
        </div>
    </div>
    """, unsafe_allow_html=True)
elif page == "🔬  Analyse avancée":

    import plotly.express as px
    import numpy as np
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import r2_score

    st.markdown("""
    <div style="margin-bottom:2rem;">
        <h1 style="font-family:'Syne',sans-serif; font-weight:800; font-size:2.2rem;
                   color:#ffffff; margin-bottom:0.3rem;">
            🔬 Analyse avancée
        </h1>
        <p style="color:#9DB8A4; font-size:1rem; font-weight:300;">
            Corrélation · Clustering K-means · Régression linéaire
        </p>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if len(df) < 5:
        st.warning("⚠️ Pas assez de données. Ajoute au moins 5 entrées.")
        st.stop()

    # ── Tabs pour les 3 analyses ───────────────────────────────
    tab1, tab2, tab3 = st.tabs([
        "🔗 Corrélation",
        "🔵 Clustering K-means",
        "📈 Régression"
    ])

    # ══════════════════════════════════════════════════════════
    # TAB 1 — CORRÉLATION
    # ══════════════════════════════════════════════════════════
    with tab1:

        st.markdown("<br>", unsafe_allow_html=True)
        section_header("Analyse de corrélation")

        st.markdown("""
        <div style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                    border-radius:14px; padding:1.2rem 1.5rem; margin-bottom:1.5rem;">
            <div style="font-size:0.88rem; color:#9DB8A4; line-height:1.8;">
                La corrélation mesure la <b style="color:#fff;">force du lien</b> entre deux variables.
                Une valeur proche de <b style="color:#2ECC71;">+1</b> = lien positif fort.
                Proche de <b style="color:#E74C3C;">-1</b> = lien négatif fort.
                Proche de <b style="color:#fff;">0</b> = pas de lien.
            </div>
        </div>
        """, unsafe_allow_html=True)

        col_g, col_d = st.columns(2)

        # ── Stress ↔ Dépenses ──
        with col_g:
            corr_sd = df["niveau_stress"].corr(df["depenses_journalieres"])

            fig_sd = px.scatter(
                df, x="depenses_journalieres", y="niveau_stress",
                color="ville", size_max=14,
                trendline="ols",
                title=f"😤 Stress ↔ 💸 Dépenses  (r = {corr_sd:.2f})",
                labels={
                    "depenses_journalieres": "Dépenses (FCFA)",
                    "niveau_stress": "Stress (1-5)"
                },
                color_discrete_sequence=px.colors.qualitative.Set2
            )
            fig_sd.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#F0F4F1", family="DM Sans"),
                title_font=dict(family="Syne", size=14, color="#ffffff"),
                legend=dict(bgcolor="rgba(0,0,0,0)"),
                xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
            )
            st.plotly_chart(fig_sd, use_container_width=True)

            # Interprétation automatique
            if corr_sd > 0.5:
                interpretation_sd = "✅ Lien positif fort : plus les dépenses augmentent, plus le stress est élevé."
            elif corr_sd > 0.2:
                interpretation_sd = "🟡 Lien positif modéré : les dépenses influencent légèrement le stress."
            elif corr_sd < -0.5:
                interpretation_sd = "✅ Lien négatif fort : plus les dépenses augmentent, moins le stress est élevé."
            elif corr_sd < -0.2:
                interpretation_sd = "🟡 Lien négatif modéré."
            else:
                interpretation_sd = "⚪ Pas de lien significatif entre dépenses et stress."

            st.markdown(f"""
            <div style="background:rgba(46,204,113,0.08); border:1px solid rgba(46,204,113,0.2);
                        border-radius:12px; padding:1rem 1.2rem; margin-top:-0.5rem;">
                <div style="font-size:0.83rem; color:#9DB8A4;">
                    <b style="color:#2ECC71;">Coefficient r = {corr_sd:.3f}</b><br>
                    {interpretation_sd}
                </div>
            </div>
            """, unsafe_allow_html=True)

        # ── Réseau ↔ Satisfaction ──
        with col_d:
            corr_rs = df["qualite_reseau"].corr(df["satisfaction"])

            fig_rs = px.scatter(
                df, x="qualite_reseau", y="satisfaction",
                color="ville", size_max=14,
                trendline="ols",
                title=f"📶 Réseau ↔ 😊 Satisfaction  (r = {corr_rs:.2f})",
                labels={
                    "qualite_reseau": "Qualité réseau (1-5)",
                    "satisfaction": "Satisfaction (1-5)"
                },
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            fig_rs.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#F0F4F1", family="DM Sans"),
                title_font=dict(family="Syne", size=14, color="#ffffff"),
                legend=dict(bgcolor="rgba(0,0,0,0)"),
                xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
            )
            st.plotly_chart(fig_rs, use_container_width=True)

            if corr_rs > 0.5:
                interpretation_rs = "✅ Lien positif fort : meilleure qualité réseau = plus grande satisfaction."
            elif corr_rs > 0.2:
                interpretation_rs = "🟡 Lien positif modéré : la qualité réseau influence un peu la satisfaction."
            elif corr_rs < -0.5:
                interpretation_rs = "✅ Lien négatif fort : paradoxalement, meilleur réseau = moins de satisfaction."
            elif corr_rs < -0.2:
                interpretation_rs = "🟡 Lien négatif modéré."
            else:
                interpretation_rs = "⚪ Pas de lien significatif entre qualité réseau et satisfaction."

            st.markdown(f"""
            <div style="background:rgba(46,204,113,0.08); border:1px solid rgba(46,204,113,0.2);
                        border-radius:12px; padding:1rem 1.2rem; margin-top:-0.5rem;">
                <div style="font-size:0.83rem; color:#9DB8A4;">
                    <b style="color:#2ECC71;">Coefficient r = {corr_rs:.3f}</b><br>
                    {interpretation_rs}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════
    # TAB 2 — CLUSTERING K-MEANS
    # ══════════════════════════════════════════════════════════
    with tab2:

        st.markdown("<br>", unsafe_allow_html=True)
        section_header("Clustering K-means")

        st.markdown("""
        <div style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                    border-radius:14px; padding:1.2rem 1.5rem; margin-bottom:1.5rem;">
            <div style="font-size:0.88rem; color:#9DB8A4; line-height:1.8;">
                Le <b style="color:#fff;">clustering K-means</b> regroupe automatiquement les utilisateurs
                en segments homogènes selon leurs comportements. Chaque groupe (cluster) représente
                un <b style="color:#2ECC71;">profil type</b> d'habitant urbain.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Paramètre k
        k = st.slider("🔢 Nombre de groupes (clusters)", min_value=2, max_value=5, value=3)

        # Variables pour le clustering
        features = ["depenses_journalieres", "niveau_stress", "qualite_reseau", "satisfaction", "prix_transport"]
        df_cluster = df[features].dropna()

        # Normalisation
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(df_cluster)

        # K-means
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        df_cluster = df_cluster.copy()
        df_cluster["Cluster"] = kmeans.fit_predict(X_scaled).astype(str)
        df_cluster["ville"] = df.loc[df_cluster.index, "ville"].values

        # Graphique scatter
        fig_cluster = px.scatter(
            df_cluster,
            x="depenses_journalieres",
            y="niveau_stress",
            color="Cluster",
            symbol="ville",
            size="qualite_reseau",
            title=f"🔵 Segmentation en {k} groupes d'utilisateurs",
            labels={
                "depenses_journalieres": "Dépenses journalières (FCFA)",
                "niveau_stress": "Niveau de stress (1-5)"
            },
            color_discrete_sequence=["#2ECC71", "#F39C12", "#E74C3C", "#3498DB", "#9B59B6"]
        )
        fig_cluster.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=15, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_cluster, use_container_width=True)

        # Profil de chaque cluster
        section_header("Profil de chaque groupe")

        centres = scaler.inverse_transform(kmeans.cluster_centers_)
        couleurs_clusters = ["#2ECC71", "#F39C12", "#E74C3C", "#3498DB", "#9B59B6"]

        cols_clusters = st.columns(k)
        for i, col in enumerate(cols_clusters):
            dep   = centres[i][0]
            stress = centres[i][1]
            reseau = centres[i][2]
            satisf = centres[i][3]
            transport = centres[i][4]
            n_membres = (df_cluster["Cluster"] == str(i)).sum()

            # Profil automatique
            if dep > df["depenses_journalieres"].median() and stress > 3:
                profil = "Urbain stressé à fortes dépenses"
                emoji = "😰"
            elif dep < df["depenses_journalieres"].median() and stress <= 3:
                profil = "Résident économe et serein"
                emoji = "😌"
            elif reseau >= 4 and satisf >= 4:
                profil = "Utilisateur connecté et satisfait"
                emoji = "😎"
            elif stress >= 4:
                profil = "Profil sous pression"
                emoji = "😤"
            else:
                profil = "Profil intermédiaire équilibré"
                emoji = "🙂"

            with col:
                st.markdown(f"""
                <div style="background:rgba(255,255,255,0.05);
                            border:1px solid {couleurs_clusters[i]}44;
                            border-top: 3px solid {couleurs_clusters[i]};
                            border-radius:14px; padding:1.2rem; text-align:center;">
                    <div style="font-size:1.8rem; margin-bottom:0.4rem;">{emoji}</div>
                    <div style="font-family:'Syne',sans-serif; font-weight:700;
                                color:#ffffff; font-size:0.9rem; margin-bottom:0.8rem;">
                        Groupe {i+1}
                    </div>
                    <div style="font-size:0.75rem; color:{couleurs_clusters[i]};
                                font-weight:600; margin-bottom:0.8rem;">
                        {profil}
                    </div>
                    <div style="font-size:0.78rem; color:#9DB8A4; line-height:1.9; text-align:left;">
                        👥 <b style="color:#fff;">{n_membres}</b> membre(s)<br>
                        💸 Dépenses : <b style="color:#fff;">{dep:,.0f} F</b><br>
                        😤 Stress : <b style="color:#fff;">{stress:.1f}/5</b><br>
                        📶 Réseau : <b style="color:#fff;">{reseau:.1f}/5</b><br>
                        😊 Satisf. : <b style="color:#fff;">{satisf:.1f}/5</b>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════
    # TAB 3 — RÉGRESSION LINÉAIRE
    # ══════════════════════════════════════════════════════════
    with tab3:

        st.markdown("<br>", unsafe_allow_html=True)
        section_header("Régression linéaire")

        st.markdown("""
        <div style="background:rgba(255,255,255,0.04); border:1px solid rgba(255,255,255,0.1);
                    border-radius:14px; padding:1.2rem 1.5rem; margin-bottom:1.5rem;">
            <div style="font-size:0.88rem; color:#9DB8A4; line-height:1.8;">
                La <b style="color:#fff;">régression linéaire</b> permet de <b style="color:#2ECC71;">prédire les dépenses</b>
                d'un habitant à partir d'autres variables. Le modèle trouve la droite
                qui passe au plus proche de tous les points.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Choix de la variable prédictrice
        var_x_options = {
            "Prix du transport": "prix_transport",
            "Durée du trajet":   "duree_trajet",
            "Niveau de stress":  "niveau_stress",
            "Qualité réseau":    "qualite_reseau",
            "Satisfaction":      "satisfaction"
        }
        var_x_label = st.selectbox(
            "📌 Variable prédictrice (X) :",
            list(var_x_options.keys())
        )
        var_x = var_x_options[var_x_label]

        # Données
        df_reg = df[[var_x, "depenses_journalieres"]].dropna()
        X = df_reg[[var_x]].values
        y = df_reg["depenses_journalieres"].values

        # Modèle
        model = LinearRegression()
        model.fit(X, y)
        y_pred = model.predict(X)
        r2 = r2_score(y, y_pred)

        # Graphique
        fig_reg = px.scatter(
            df_reg, x=var_x, y="depenses_journalieres",
            title=f"📈 Prédiction des dépenses selon {var_x_label}",
            labels={
                var_x: var_x_label,
                "depenses_journalieres": "Dépenses (FCFA)"
            },
            color_discrete_sequence=["#2ECC71"],
            opacity=0.75
        )

        # Droite de régression
        x_line = np.linspace(X.min(), X.max(), 100)
        y_line = model.predict(x_line.reshape(-1, 1))

        fig_reg.add_scatter(
            x=x_line, y=y_line,
            mode="lines",
            name="Droite de régression",
            line=dict(color="#F39C12", width=3, dash="solid")
        )

        fig_reg.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=15, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_reg, use_container_width=True)

        # Résultats du modèle
        col_r1, col_r2, col_r3 = st.columns(3)
        with col_r1:
            st.metric("📐 Coefficient R²", f"{r2:.3f}")
        with col_r2:
            st.metric("📊 Pente (β₁)", f"{model.coef_[0]:,.2f}")
        with col_r3:
            st.metric("📍 Intercept (β₀)", f"{model.intercept_:,.0f}")

        # Interprétation R²
        if r2 > 0.7:
            qualite = "🟢 Excellent"
            explication = f"Le modèle explique <b>{r2*100:.1f}%</b> de la variance des dépenses. Très bon ajustement."
        elif r2 > 0.4:
            qualite = "🟡 Acceptable"
            explication = f"Le modèle explique <b>{r2*100:.1f}%</b> de la variance. Ajustement modéré."
        else:
            qualite = "🔴 Faible"
            explication = f"Le modèle n'explique que <b>{r2*100:.1f}%</b> de la variance. D'autres variables influencent davantage les dépenses."

        st.markdown(f"""
        <div style="background:rgba(46,204,113,0.08); border:1px solid rgba(46,204,113,0.2);
                    border-radius:14px; padding:1.4rem 1.8rem; margin-top:1rem;">
            <div style="font-family:'Syne',sans-serif; font-weight:700;
                        color:#ffffff; margin-bottom:0.6rem;">
                📋 Interprétation du modèle — Qualité : {qualite}
            </div>
            <div style="font-size:0.88rem; color:#9DB8A4; line-height:1.9;">
                {explication}<br>
                📌 Équation : <b style="color:#2ECC71;">Dépenses = {model.coef_[0]:,.1f} × {var_x_label} + {model.intercept_:,.0f}</b><br>
                📌 Interprétation : quand <b style="color:#fff;">{var_x_label}</b> augmente de 1 unité,
                les dépenses varient de <b style="color:#F39C12;">{model.coef_[0]:+,.0f} FCFA</b>.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Simulateur de prédiction
        st.markdown("<br>", unsafe_allow_html=True)
        section_header("Simulateur de prédiction")

        val_min = float(df[var_x].min())
        val_max = float(df[var_x].max())
        val_moy = float(df[var_x].mean())

        val_input = st.slider(
            f"Valeur de {var_x_label} :",
            min_value=val_min,
            max_value=val_max,
            value=val_moy,
            step=(val_max - val_min) / 100
        )

        prediction = model.predict([[val_input]])[0]

        st.markdown(f"""
        <div style="background:linear-gradient(135deg, rgba(27,107,58,0.3), rgba(13,27,20,0.5));
                    border:1px solid rgba(46,204,113,0.3); border-radius:16px;
                    padding:1.8rem; text-align:center; margin-top:0.5rem;">
            <div style="font-size:0.8rem; color:#9DB8A4; text-transform:uppercase;
                        letter-spacing:0.1em; margin-bottom:0.5rem;">
                Dépenses prédites pour {var_x_label} = {val_input:.1f}
            </div>
            <div style="font-family:'Syne',sans-serif; font-size:2.8rem;
                        font-weight:800; color:#2ECC71;">
                {prediction:,.0f} FCFA
            </div>
        </div>
        """, unsafe_allow_html=True)
elif page == "📈  Dashboard":

    import plotly.express as px

    st.markdown("""
    <div style="margin-bottom:2rem;">
        <h1 style="font-family:'Syne',sans-serif; font-weight:800; font-size:2.2rem;
                   color:#ffffff; margin-bottom:0.3rem;">
            📈 Dashboard interactif
        </h1>
        <p style="color:#9DB8A4; font-size:1rem; font-weight:300;">
            Vue d'ensemble filtrée · Résumé automatique intelligent
        </p>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if len(df) < 2:
        st.warning("⚠️ Pas assez de données. Ajoute au moins 2 entrées.")
        st.stop()

    # ══════════════════════════════════════════════════════════
    # FILTRES
    # ══════════════════════════════════════════════════════════
    section_header("Filtres")

    col_f1, col_f2, col_f3 = st.columns(3)

    with col_f1:
        villes_dispo = ["Toutes"] + sorted(df["ville"].unique().tolist())
        filtre_ville = st.selectbox("🏙️ Ville", villes_dispo)

    with col_f2:
        zones_dispo = ["Toutes"] + sorted(df["zone"].unique().tolist())
        filtre_zone = st.selectbox("📍 Zone", zones_dispo)

    with col_f3:
        ops_dispo = ["Tous"] + sorted(df["operateur_reseau"].unique().tolist())
        filtre_op = st.selectbox("📱 Opérateur", ops_dispo)

    # Application des filtres
    df_filtre = df.copy()
    if filtre_ville != "Toutes":
        df_filtre = df_filtre[df_filtre["ville"] == filtre_ville]
    if filtre_zone != "Toutes":
        df_filtre = df_filtre[df_filtre["zone"] == filtre_zone]
    if filtre_op != "Tous":
        df_filtre = df_filtre[df_filtre["operateur_reseau"] == filtre_op]

    if len(df_filtre) == 0:
        st.warning("⚠️ Aucune donnée ne correspond à ces filtres.")
        st.stop()

    # ══════════════════════════════════════════════════════════
    # KPIs FILTRÉS
    # ══════════════════════════════════════════════════════════
    section_header("Indicateurs filtrés")

    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        st.metric("📋 Entrées", len(df_filtre))
    with k2:
        st.metric("💸 Dépenses moy.",
                  f"{df_filtre['depenses_journalieres'].mean():,.0f} F")
    with k3:
        st.metric("😤 Stress moy.",
                  f"{df_filtre['niveau_stress'].mean():.1f}/5")
    with k4:
        st.metric("📶 Réseau moy.",
                  f"{df_filtre['qualite_reseau'].mean():.1f}/5")
    with k5:
        st.metric("😊 Satisfaction",
                  f"{df_filtre['satisfaction'].mean():.1f}/5")

    st.markdown("<br>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════
    # RÉSUMÉ AUTOMATIQUE INTELLIGENT
    # ══════════════════════════════════════════════════════════
    section_header("Résumé automatique")

    dep_moy   = df_filtre["depenses_journalieres"].mean()
    stress_moy = df_filtre["niveau_stress"].mean()
    reseau_moy = df_filtre["qualite_reseau"].mean()
    satisf_moy = df_filtre["satisfaction"].mean()
    n_entrees  = len(df_filtre)
    villes_rep = df_filtre["ville"].nunique()

    # Génération du texte intelligent
    contexte = f"{filtre_ville if filtre_ville != 'Toutes' else 'l\'ensemble des villes'}"

    if stress_moy >= 4:
        stress_txt = "un niveau de stress <b style='color:#E74C3C;'>très élevé</b>"
    elif stress_moy >= 3:
        stress_txt = "un niveau de stress <b style='color:#F39C12;'>modéré</b>"
    else:
        stress_txt = "un niveau de stress <b style='color:#2ECC71;'>faible</b>"

    if reseau_moy >= 4:
        reseau_txt = "une <b style='color:#2ECC71;'>excellente</b> qualité réseau"
    elif reseau_moy >= 3:
        reseau_txt = "une qualité réseau <b style='color:#F39C12;'>acceptable</b>"
    else:
        reseau_txt = "une <b style='color:#E74C3C;'>mauvaise</b> qualité réseau"

    if satisf_moy >= 4:
        satisf_txt = "une satisfaction générale <b style='color:#2ECC71;'>élevée</b>"
    elif satisf_moy >= 3:
        satisf_txt = "une satisfaction <b style='color:#F39C12;'>moyenne</b>"
    else:
        satisf_txt = "une satisfaction <b style='color:#E74C3C;'>faible</b>"

    op_dominant = df_filtre["operateur_reseau"].value_counts().idxmax()
    zone_dom    = df_filtre["zone"].value_counts().idxmax()

    resume = f"""
    Sur la base de <b style='color:#2ECC71;'>{n_entrees} observation(s)</b> couvrant {contexte}
    ({villes_rep} ville(s) représentée(s)), l'analyse révèle que les habitants affichent
    {stress_txt}, des dépenses journalières moyennes de
    <b style='color:#2ECC71;'>{dep_moy:,.0f} FCFA</b>, {reseau_txt} et {satisf_txt}.<br><br>
    La zone la plus représentée est <b style='color:#fff;'>{zone_dom}</b> et
    l'opérateur réseau dominant est <b style='color:#fff;'>{op_dominant}</b>.
    """

    st.markdown(f"""
    <div style="background:linear-gradient(135deg, rgba(27,107,58,0.2), rgba(13,27,20,0.4));
                border:1px solid rgba(46,204,113,0.25); border-radius:16px;
                padding:1.8rem 2rem; line-height:1.9;">
        <div style="font-family:'Syne',sans-serif; font-weight:700; color:#ffffff;
                    font-size:1rem; margin-bottom:0.8rem;">
            🤖 Analyse automatique
        </div>
        <div style="font-size:0.9rem; color:#9DB8A4;">
            {resume}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════
    # GRAPHIQUES DYNAMIQUES
    # ══════════════════════════════════════════════════════════
    section_header("Visualisations dynamiques")

    col_g1, col_g2 = st.columns(2)

    with col_g1:
        # Évolution temporelle des dépenses
        df_filtre_sorted = df_filtre.copy()
        df_filtre_sorted["date_heure"] = pd.to_datetime(
            df_filtre_sorted["date_heure"], errors="coerce"
        )
        df_filtre_sorted = df_filtre_sorted.sort_values("date_heure")

        fig_time = px.line(
            df_filtre_sorted,
            x="date_heure",
            y="depenses_journalieres",
            color="ville",
            title="📅 Évolution des dépenses dans le temps",
            labels={
                "date_heure": "Date",
                "depenses_journalieres": "Dépenses (FCFA)"
            },
            markers=True,
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig_time.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_time, use_container_width=True)

    with col_g2:
        # Radar stress / réseau / satisfaction par ville
        df_radar = df_filtre.groupby("ville")[
            ["niveau_stress", "qualite_reseau", "satisfaction"]
        ].mean().reset_index()

        fig_bar_group = px.bar(
            df_radar.melt(id_vars="ville",
                          value_vars=["niveau_stress", "qualite_reseau", "satisfaction"],
                          var_name="Indicateur", value_name="Valeur"),
            x="ville", y="Valeur", color="Indicateur",
            barmode="group",
            title="📊 Stress · Réseau · Satisfaction par ville",
            labels={"ville": "Ville", "Valeur": "Score (1-5)"},
            color_discrete_map={
                "niveau_stress":          "#E74C3C",
                "qualite_reseau":         "#3498DB",
                "satisfaction":           "#2ECC71"
            }
        )
        fig_bar_group.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_bar_group, use_container_width=True)

    # ── Deuxième ligne de graphiques ──
    col_g3, col_g4 = st.columns(2)

    with col_g3:
        fig_dep_zone = px.box(
            df_filtre, x="zone", y="depenses_journalieres",
            color="zone",
            title="💸 Dépenses par type de zone",
            labels={"zone": "Zone", "depenses_journalieres": "Dépenses (FCFA)"},
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_dep_zone.update_layout(
            showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_dep_zone, use_container_width=True)

    with col_g4:
        fig_scatter = px.scatter(
            df_filtre,
            x="duree_trajet",
            y="depenses_journalieres",
            color="ville",
            size="niveau_stress",
            title="🚌 Durée trajet vs Dépenses (taille = stress)",
            labels={
                "duree_trajet": "Durée trajet (min)",
                "depenses_journalieres": "Dépenses (FCFA)"
            },
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_scatter.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#F0F4F1", family="DM Sans"),
            title_font=dict(family="Syne", size=14, color="#ffffff"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.07)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.07)")
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════
    # TABLEAU DES DONNÉES FILTRÉES
    # ══════════════════════════════════════════════════════════
    section_header("Données filtrées")

    st.dataframe(df_filtre, use_container_width=True, height=260)
    st.caption(f"📂 {len(df_filtre)} entrée(s) affichée(s) sur {len(df)} au total")

    # Footer
    st.markdown("""
    <div class="footer-bar">
        SmartCity Insights Cameroun · Projet académique INF 232 EC2 · Université de Yaoundé I · 2025
    </div>
    """, unsafe_allow_html=True)