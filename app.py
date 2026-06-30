import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Load secret API key securely
load_dotenv()

def run_langchain_marketing_agent(topic, platform):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.7
    )
    
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", (
            "You are an elite, autonomous Social Media Manager AI Agent (Digital FTE). "
            "Your task is to analyze the user's raw topic and autonomously craft highly compelling, "
            "platform-specific copy designed to maximize viral engagement. "
            "Use appropriate line-breaks, emojis, formatting, and hashtags matching the target channel's style."
        )),
        ("user", "Create a high-converting post for {platform} about the following topic: '{topic}'.")
    ])
    
    chain = prompt_template | llm | StrOutputParser()
    return chain.invoke({"platform": platform, "topic": topic})

# --- Premium Layout & Styling Configuration ---
st.set_page_config(
    page_title="Digital FTE Workspace", 
    page_icon="⚡", 
    layout="wide"
)

# Bulletproof Clean CSS (Zero layout breakages, high visibility)
st.markdown("""
    <style>
    /* Dark Slate Background */
    .stApp {
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    
    /* Input Boxes: High contrast text */
    .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border: 2px solid #334155 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    div[data-baseweb="popover"] ul {
        background-color: #ffffff !important;
        color: #0f172a !important;
    }

    /* Primary Launch Button styling */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        color: white !important;
        border: none !important;
        padding: 12px !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        width: 100%;
        box-shadow: 0 4px 14px rgba(59, 130, 246, 0.4);
    }
    
    /* Tighten up spacing elements globally */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 0rem !important;
    }
    
    div[data-testid="stVerticalBlock"] {
        gap: 0.5rem !important;
    }
    /* FORCE TOP RIGHT DEPLOY BUTTON AND TEXT TO BLACK */
    .stAppDeployButton, 
    .stAppDeployButton *, 
    button[data-testid="stAppDeployButton"] {
        color: #000000 !important;
        fill: #000000 !important;
        border-color: #000000 !important;
    }

    /* FORCE THE 3-DOTS BUTTON AND ALL HEADER ICONS TO BLACK */
    header [data-testid="stAppToolbar"] button,
    header [data-testid="stAppToolbar"] svg,
    header [data-testid="stAppToolbar"] path,
    .stAppHeaderButton,
    .stAppHeaderButton * {
        color: #000000 !important;
        fill: #000000 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER BAR SECTION ---
st.markdown("<h1 style='text-align: center; color: #ffffff; margin-bottom:0;'>💼 ORCHESTRATION PROTOCOL: DIGITAL FTE</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; font-size: 1.1rem; margin-top:5px; margin-bottom: 5px;'>Autonomous Core Pipeline Framework</p>", unsafe_allow_html=True)

# Thick neon glowing separator line
st.markdown("<div style='height: 5px; background: linear-gradient(90deg, #3b82f6, #06b6d4, #3b82f6); border-radius: 10px; margin-bottom: 1.5rem; box-shadow: 0px 4px 15px rgba(6, 182, 212, 0.4);'></div>", unsafe_allow_html=True)

# --- SYSTEM METRICS (Now a clean horizontal row right under header) ---
m_col1, m_col2 = st.columns(2)
with m_col1:
    with st.container(border=True):
        st.markdown("<p style='margin:0; font-size:0.9rem; color:#94a3b8;'>🧑‍💻 ACTIVE PERSONNEL ALLOCATION</p><h4 style='color:#3b82f6; margin:0;'>1 Digital FTE Agent</h4>", unsafe_allow_html=True)
with m_col2:
    with st.container(border=True):
        st.markdown("<p style='margin:0; font-size:0.9rem; color:#94a3b8;'>⚙️ ENGINE ARCHITECTURE CONNECTION</p><h4 style='color:#06b6d4; margin:0;'>LangChain + Gemini 2.5 Flash</h4>", unsafe_allow_html=True)

st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)

# --- MAIN FORM SECTION (Full width for instant vertical stack) ---
topic_input = st.text_input(
    "🎯 Enter Core Topic Directives:", 
    placeholder="Type your content prompt strategy here..."
)
platform_input = st.selectbox(
    "📱 Optimization Target Channel:", 
    ["LinkedIn Professional", "Twitter/X Viral Thread", "Instagram Strategic Copy"]
)

st.markdown("<div style='margin-top: 10px;'></div>", unsafe_allow_html=True)
submit_btn = st.button("🚀 DEPLOY AUTONOMOUS AGENT TASK")

# --- EXECUTION ENGINE OUTPUT (Sits directly underneath button) ---
# --- EXECUTION ENGINE OUTPUT ---
if submit_btn:
    if not topic_input:
        st.warning("⚠️ Access Refused: Enter a topic concept to proceed.")
    else:
        with st.spinner("🤖 Active: Executing backend pipeline generation protocols..."):
            try:
                # Run the backend chain
                result = run_langchain_marketing_agent(topic_input, platform_input)
                
                # 1. Single execution success alert
                st.success("⚡ Operational task executed successfully!")
                
                # 2. Perfect, bounded box container using native Streamlit chat formatting
                # (Forces a closed, clean container that does not go infinite)
                with st.container(border=True):
                    st.markdown(f"### 📝 Generated Asset ({platform_input})")
                    st.markdown(result)

                st.write("")
                st.write("")
                st.write("")
                st.write("")


                    
            except Exception as e:
                st.error(f"🛑 Framework Pipeline Interrupted: {e}")