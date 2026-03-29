import streamlit as st

def apply_common_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

        /* === 1. Base Reset === */
        html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
            font-family: 'Inter', sans-serif !important;
            background-color: #f5f3ee !important;
            color: #2f4f2f !important;
            margin: 0 !important;
            padding: 0 !important;
        }
        
        /* Hide all Streamlit cruft */
        [data-testid="collapsedControl"], header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
        .stDeployButton { display: none !important; }

        /* Remove default Streamlit padding entirely to take full width */
        .block-container { 
            max-width: 90% !important; 
            padding: 2rem 0 !important; 
            margin: 0 auto !important; 
        }

        /* === 2. Typography Hierarchy === */
        h1, h2, h3, h4, .serif-font { font-family: 'Playfair Display', serif !important; color: #1a331a !important; }
        p { color: #5a7a5a !important; line-height: 1.7 !important; font-size: 1.15rem !important; }

        /* === 3. Custom Top Navigation === */
        .custom-navbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 2.5rem 0;
            margin-bottom: 2rem;
            width: 100%;
        }
        .nav-logo-text { font-family: 'Playfair Display', serif; font-size: 2rem; font-weight: 700; color: #1a331a; margin: 0; }
        
        /* Styling Streamlit Page Links inside Navbar */
        [data-testid="stPageLink-NavLink"] {
            background: transparent !important;
            text-decoration: none !important;
            padding: 0 !important;
            border-radius: 0 !important;
            background-color: transparent !important;
        }
        [data-testid="stPageLink-NavLink"] p {
            color: #4a6b4a !important; 
            font-weight: 500 !important; 
            font-size: 1.1rem !important; 
            margin: 0 !important;
        }
        [data-testid="stPageLink-NavLink"]:hover p { color: #6aa84f !important; }

        /* === 4. Hero Grid === */
        .hero-layout {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 5rem;
            align-items: center;
            min-height: 70vh;
            margin-bottom: 8rem;
        }
        .hero-left-content { margin-top: 4rem; }
        .hero-left-content h1 {
            font-size: 5rem !important; 
            font-weight: 700 !important; 
            line-height: 1.05 !important;
            margin: 0 0 2rem 0 !important;
            letter-spacing: -1.5px !important;
        }
        .hero-left-content p {
            max-width: 90%;
            margin-bottom: 3rem !important;
            color: #4a6b4a !important;
            font-size: 1.2rem !important;
        }
        
        /* The Hero Image */
        .hero-right-image {
             width: 100%; height: 600px;
             object-fit: cover !important;
             border-radius: 20px 200px 20px 20px; /* Soft botanical arch shape */
             box-shadow: 0 20px 50px rgba(0,0,0,0.06);
        }

        /* === 5. Streamlit Button Overrides (Pixel Perfect) === */
        /* Target exact primary green button */
        .stButton button[kind="primary"] {
            background-color: #6aa84f !important;
            color: white !important;
            border: none !important;
            border-radius: 50px !important;
            padding: 24px 44px !important;
            font-size: 1.15rem !important;
            font-weight: 500 !important;
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
            box-shadow: 0 10px 20px rgba(106, 168, 79, 0.2) !important;
            width: 100%;
        }
        .stButton button[kind="primary"]:hover {
            transform: translateY(-3px) !important; 
            box-shadow: 0 15px 30px rgba(106, 168, 79, 0.4) !important; 
            background-color: #558a3d !important;
        }
        
        /* Secondary Button Style */
        .stButton button[kind="secondary"] {
            background-color: transparent !important;
            color: #2f4f2f !important;
            border: 2px solid #2f4f2f !important;
            border-radius: 50px !important;
            padding: 22px 42px !important; /* adjust for border */
            font-size: 1.15rem !important;
            font-weight: 500 !important;
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
            width: 100%;
        }
        .stButton button[kind="secondary"]:hover {
            background-color: #2f4f2f !important;
            color: #f5f3ee !important;
            transform: translateY(-3px) !important;
        }

        /* === 6. Discover Section (Text + Collage) === */
        .discover-layout {
            display: grid;
            grid-template-columns: 4fr 5fr;
            gap: 6rem;
            align-items: center;
            margin-bottom: 10rem;
        }
        .discover-left h2 {
            font-size: 3.5rem !important; 
            line-height: 1.1 !important;
            margin: 0 0 1.5rem 0 !important;
        }
        
        /* True Image Collage implemented without st.image for layout control */
        .true-collage-wrapper {
            display: grid;
            grid-template-columns: 1fr 1fr;
            grid-template-rows: 250px 250px;
            gap: 24px;
            position: relative;
        }
        .collage-img-1 { width: 100%; height: 100%; object-fit: cover !important; border-radius: 20px; grid-row: span 2; box-shadow: 0 10px 40px rgba(0,0,0,0.06); }
        .collage-img-2 { width: 100%; height: 100%; object-fit: cover !important; border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.06); transform: translateY(-40px); }
        .collage-img-3 { width: 100%; height: 100%; object-fit: cover !important; border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.06); }

        /* === 7. Third Section (Editorial Feature Cards) === */
        .features-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 3rem;
            max-width: 1100px;
            margin: 0 auto 8rem auto;
        }
        .pixel-card {
            background: #ffffff;
            border-radius: 24px;
            padding: 3.5rem 2.5rem;
            box-shadow: 0 10px 40px rgba(0,0,0,0.02);
            transition: transform 0.4s ease, box-shadow 0.4s ease;
            text-align: left;
            border: 1px solid #efece1;
        }
        .pixel-card:hover { 
            transform: translateY(-8px); 
            box-shadow: 0 20px 60px rgba(0,0,0,0.06); 
            border-color: #dee0d5;
        }
        .pixel-card .icon { font-size: 3rem; color: #6aa84f; margin-bottom: 1.5rem; }
        .pixel-card h3 { font-size: 1.8rem; margin: 0 0 1rem 0; color: #1a331a; }
        .pixel-card p { color: #5a7a5a; font-size: 1.05rem; }

        /* === Global Footer Override === */
        .final-footer {
            border-top: 1px solid #e1dece;
            padding: 4rem 0;
            text-align: center;
            font-size: 0.95rem;
            color: #8C9C8C;
        }
        .final-footer a { color: #6aa84f; font-weight: 500; text-decoration: none; }
        
    </style>
    """, unsafe_allow_html=True)

def render_footer():
    st.markdown("""
    <div class="final-footer">
        <strong style="color: #2f4f2f; font-family: 'Playfair Display', serif; font-size: 1.3rem;">MedPlant AI</strong><br><br>
        Instantly identify medicinal plants using AI technology.<br>
        Powered by <a href="https://my.plantnet.org/" target="_blank">PlantNet</a> & <a href="https://www.wikipedia.org/" target="_blank">Wikipedia</a>
    </div>
    """, unsafe_allow_html=True)
