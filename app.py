import streamlit as st
from theme import apply_common_styles, render_footer

st.set_page_config(page_title="MedPlant AI", page_icon="🌿", layout="wide", initial_sidebar_state="collapsed")
apply_common_styles()

# ---------------------------------------------------------
# 1. Custom Top Navbar
# ---------------------------------------------------------
st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

# Combine logo and links into a single row of columns to prevent misaligned blank spaces
c1, c2, c3, c4, c5 = st.columns([4, 1, 1.3, 1, 1])
with c1:
    st.markdown('<div class="nav-logo-text" style="padding-top: 0.1rem;">MedPlant AI</div>', unsafe_allow_html=True)
with c2: st.page_link("app.py", label="Home")
with c3: st.page_link("pages/1_🔬_Detect_Plant.py", label="Identify Plant")
with c4: st.page_link("pages/2_ℹ️_About.py", label="About")
with c5: st.page_link("pages/3_📊_Dataset.py", label="Contact")

st.markdown("<div style='height: 3rem;'></div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# 2. Hero Section (Custom Grid via Columns for Buttons integration)
# ---------------------------------------------------------
hero_c1, hero_c2 = st.columns([1.2, 1], gap="large")

with hero_c1:
    st.markdown("""
    <div class="hero-left-content">
        <h1>Identify Medicinal<br>Plants Instantly</h1>
        <p>Upload leaf images to our AI engine to instantly identify plant species and discover their historical, traditional, and modern medicinal uses.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Buttons aligned natively
    b_col1, b_col2, _ = st.columns([1.5, 1.5, 0.5])
    with b_col1:
        if st.button("Upload Image", type="primary", use_container_width=True):
            st.switch_page("pages/1_🔬_Detect_Plant.py")
    with b_col2:
        if st.button("Learn More", type="secondary", use_container_width=True):
            st.switch_page("pages/2_ℹ️_About.py")

with hero_c2:
    st.markdown("""
    <img src="https://images.unsplash.com/photo-1493673272479-a20888bcee10?q=80&w=1000&auto=format&fit=crop" class="hero-right-image" alt="Medicinal leaf">
    """, unsafe_allow_html=True)

st.markdown("<div style='height: 4rem;'></div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# 3. Discover Section (Complex Layout Matrix)
# ---------------------------------------------------------
disc_c1, disc_c2 = st.columns([1, 1.2], gap="large")

with disc_c1:
    st.markdown("""
    <div class="discover-left">
        <h2 style="font-size: 3.5rem !important; line-height: 1.1 !important; color:#1a331a; margin-bottom: 2rem !important;">Discover Medicinal<br>Plants and Their Uses</h2>
        <p style="color: #5a7a5a !important; font-size: 1.2rem !important; line-height: 1.7 !important; margin-bottom: 3rem !important;">
        Humans have relied on nature for thousands of years to heal and soothe. Our botanical database connects modern computer vision with vast encyclopedic knowledge. Upload a photo, and let our system cross-reference the finest botanical datasets instantly.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # We create a specific column just to wrap the button neatly
    sub_c1, sub_c2 = st.columns([1, 1.5])
    with sub_c1:
        if st.button("Identify Plant", type="primary", use_container_width=True):
            st.switch_page("pages/1_🔬_Detect_Plant.py")

with disc_c2:
    st.markdown("""
    <div class="true-collage-wrapper">
        <img class="collage-img-1" src="https://images.unsplash.com/photo-1477554193778-9562c28588c0?q=80&w=800&auto=format&fit=crop">
        <img class="collage-img-2" src="https://images.unsplash.com/photo-1600551862448-1c0db33bf726?q=80&w=800&auto=format&fit=crop">
        <img class="collage-img-3" src="https://plus.unsplash.com/premium_photo-1663962158765-982d6ad0d006?q=80&w=800&auto=format&fit=crop">
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height: 5rem;'></div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# 4. Feature Cards
# ---------------------------------------------------------
# We output them as pure HTML grid via our pre-defined 'features-grid' CSS class
# This gives us exact pixel-perfect dropshadows and scaling.
st.markdown("""
<div class="features-grid">
    <div class="pixel-card">
        <div class="icon">🌿</div>
        <h3>Plant Identification</h3>
        <p>Instantly recognize thousands of plant species with our advanced PlantNet API integration. Perfect accuracy in seconds.</p>
    </div>
    <div class="pixel-card">
        <div class="icon">💊</div>
        <h3>Medicinal Uses</h3>
        <p>Access extensive localized Wikipedia knowledge detailing historical pharmacology, therapeutic value, and traditional uses.</p>
    </div>

</div>
""", unsafe_allow_html=True)

# --- Footer ---
render_footer()
