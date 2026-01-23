import os
# WORKAROUND: Fix protobuf crash on generic cloud environments
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

import streamlit as st
from PIL import Image
import time
import os
import sys
import importlib

# Add src to path (pointing to parent directory 'src')
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

# Reload modules to ensure latest logic is used
try:
    import knowledge_base
    importlib.reload(knowledge_base)
    import inference
    importlib.reload(inference)
    from inference import predict_food
except ImportError:
    st.error("Backend modules not found. Please ensure 'src' directory exists.")
    def predict_food(path): return {"error": "Module not found"}

# Page Config
st.set_page_config(
    page_title="NutriScan AI",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for Premium Modern Look ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

    /* Global Theme */
    .stApp {
        background-color: #0E1117;
        background-image: radial-gradient(circle at 50% 0%, #1c2333 0%, #0E1117 70%);
        font-family: 'Inter', sans-serif;
        color: #FFFFFF;
    }
    
    /* Typography */
    h1 {
        font-weight: 800;
        letter-spacing: -1px;
        background: -webkit-linear-gradient(45deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    h3 {
        font-weight: 600;
        color: #E0E0E0;
    }
    p {
        color: #B0B0C0;
    }

    /* Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    }

    /* Verdict Badge */
    .verdict-badge {
        display: inline-block;
        padding: 8px 20px;
        border-radius: 50px;
        font-weight: 800;
        font-size: 1.5rem;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin: 10px 0;
    }
    .badge-healthy {
        background: rgba(0, 230, 118, 0.15);
        color: #00e676;
        border: 1px solid rgba(0, 230, 118, 0.3);
        box-shadow: 0 0 20px rgba(0, 230, 118, 0.2);
    }
    .badge-unhealthy {
        background: rgba(255, 23, 68, 0.15);
        color: #ff1744;
        border: 1px solid rgba(255, 23, 68, 0.3);
        box-shadow: 0 0 20px rgba(255, 23, 68, 0.2);
    }

    /* Nutrient Bars */
    .nutri-row {
        display: flex;
        align-items: center;
        margin-bottom: 12px;
    }
    .nutri-label {
        width: 120px;
        font-weight: 500;
        color: #DDD;
    }
    .bar-bg {
        flex-grow: 1;
        height: 8px;
        background: #2D3446;
        border-radius: 4px;
        overflow: hidden;
    }
    .bar-fill {
        height: 100%;
        border-radius: 4px;
        transition: width 1s ease-in-out;
    }
    .nutri-val {
        width: 60px;
        text-align: right;
        font-size: 0.9rem;
        font-weight: 600;
    }

    /* Uploader */
    .stFileUploader {
        padding: 30px;
        border: 2px dashed #444;
        border-radius: 12px;
        text-align: center;
        transition: border 0.3s;
    }
    .stFileUploader:hover {
        border-color: #3a7bd5;
    }
    </style>
""", unsafe_allow_html=True)

# --- Helper Logic ---
def get_bar_color(nutrient, level):
    """Returns color hex code based on nutrient logic."""
    if nutrient == "Vegetables":
        return "#00e676" if level == "High" else "#ff9100" if level == "Medium" else "#ff1744"
    elif nutrient == "Carbohydrates":
        return "#ff1744" if level in ["High", "Very High"] else "#ff9100" if level == "Medium" else "#00e676"
    elif nutrient == "Protein":
        return "#00e5ff" if level == "High" else "#00b0ff" if level == "Medium" else "#ff9100"
    return "#888"

def get_bar_width(level):
    if level == "Very High": return "95%"
    if level == "High": return "80%"
    if level == "Medium": return "50%"
    if level == "Low": return "20%"
    return "5%"

# --- Main UI ---

# Sidebar Info
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2921/2921226.png", width=60)
    st.markdown("## NutriScan AI")
    st.info("Advanced Food Analysis Powered by MobileNetV2")
    st.markdown("""
    **How it works**
    1. AI detects the food object.
    2. Maps to nutrient profile.
    3. Analyzes health impact.
    """)
    st.markdown("---")
    st.caption("v2.1 • Enhanced Vocabulary")

# Hero Section
col_hero_1, col_hero_2, col_hero_3 = st.columns([1, 2, 1])
with col_hero_2:
    st.markdown("<h1 style='text-align: center;'>NutriScan AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Instant Nutritional Analysis & Health Scoring</p>", unsafe_allow_html=True)

# Upload Section
st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("", type=["jpg", "png", "jpeg"], help="Drag & Drop your food image here")

if uploaded_file:
    # Save & Load
    temp_path = "temp_img.jpg"
    img = Image.open(uploaded_file)
    img.save(temp_path)
    
    st.markdown("---")
    
    # Analysis UI Grid
    col_left, col_right = st.columns([1, 1.2])
    
    with col_left:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.image(img, use_container_width=True, caption="Your Meal")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_right:
        with st.spinner("🔍 Analyzing components..."):
            time.sleep(0.8) # UX smoothing
            result = predict_food(temp_path)
            
        if "error" in result:
            st.error(result["error"])
        else:
            # Verdict Card
            is_healthy = result.get('is_healthy', False)
            verdict_cls = "badge-healthy" if is_healthy else "badge-unhealthy"
            verdict_txt = "HEALTHY CHOICE" if is_healthy else "UNHEALTHY"
            
            # Detected Item Display
            detected_name = result.get('food_category', 'Unknown').replace('_', ' ').title()
            
            st.markdown(f"""
            <div class='glass-card'>
                <div style='text-align:center;'>
                    <div style='font-size: 0.9rem; text-transform: uppercase; color: #888; margin-bottom:5px;'>AI Detection</div>
                    <div style='font-size: 1.8rem; font-weight: 700; color: #FFF; margin-bottom: 15px;'>{detected_name}</div>
                    <div class='verdict-badge {verdict_cls}'>{verdict_txt}</div>
                    <p style='margin-top: 15px; font-style: italic;'>"{result.get('description', '')}"</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Nutrient Bars
            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
            st.markdown("### Nutrient Profile")
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            
            for nut in ["Vegetables", "Carbohydrates", "Protein"]:
                key = "veg" if nut == "Vegetables" else "carb" if nut == "Carbohydrates" else "protein"
                level = result.get(key, "Unknown")
                color = get_bar_color(nut, level)
                width = get_bar_width(level)
                
                st.markdown(f"""
                <div class='nutri-row'>
                    <div class='nutri-label'>{nut}</div>
                    <div class='bar-bg'>
                        <div class='bar-fill' style='width: {width}; background: {color};'></div>
                    </div>
                    <div class='nutri-val' style='color: {color};'>{level}</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

else:
    # Empty State Helper
    st.markdown("""
    <div style='text-align: center; margin-top: 50px; color: #555;'>
        <p>👆 Upload an image to begin the analysis</p>
    </div>
    """, unsafe_allow_html=True)
