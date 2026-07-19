import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
import time

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="MediAssist AI - Your Medical Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional medical UI
st.markdown("""
    <style>
        /* Main container */
        .main {
            background-color: #f8f9fa;
        }
        
        /* Header styling */
        .header-container {
            background: linear-gradient(135deg, #1a5276, #2e86c1);
            padding: 1.5rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .header-title {
            color: white;
            font-size: 2.5rem;
            font-weight: 700;
            text-align: center;
            margin: 0;
        }
        
        .header-subtitle {
            color: #d4e6f1;
            text-align: center;
            font-size: 1rem;
            margin-top: 0.5rem;
        }
        
        /* Chat message styling */
        .user-message {
            background-color: #eaf2f8;
            padding: 12px 18px;
            border-radius: 18px 18px 18px 5px;
            margin: 8px 0;
            max-width: 80%;
            float: right;
            clear: both;
            color: #1a5276;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .bot-message {
            background: linear-gradient(135deg, #ffffff, #f8f9fa);
            padding: 12px 18px;
            border-radius: 18px 18px 5px 18px;
            margin: 8px 0;
            max-width: 80%;
            float: left;
            clear: both;
            border-left: 4px solid #2e86c1;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Sidebar styling */
        .sidebar-content {
            background-color: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        .disclaimer {
            background-color: #fef9e7;
            padding: 1rem;
            border-radius: 8px;
            border-left: 4px solid #f39c12;
            margin-top: 1rem;
            font-size: 0.9rem;
        }
        
        .emergency-box {
            background-color: #fdedec;
            padding: 1rem;
            border-radius: 8px;
            border-left: 4px solid #e74c3c;
            margin-top: 1rem;
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(135deg, #1a5276, #2e86c1);
            color: white;
            border: none;
            padding: 0.5rem 2rem;
            border-radius: 25px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(46, 134, 193, 0.3);
        }
        
        /* Input styling */
        .stTextInput > div > div > input {
            border-radius: 25px;
            border: 2px solid #2e86c1;
            padding: 0.5rem 1rem;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            color: #7f8c8d;
            font-size: 0.8rem;
            margin-top: 2rem;
            padding-top: 1rem;
            border-top: 1px solid #e0e0e0;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="""You are MediAssist, a professional medical AI agent. 
        Always:
        1. Be empathetic and compassionate
        2. Provide clear, evidence-based medical information
        3. Emphasize that you're an AI assistant, not a replacement for doctors
        4. Encourage seeking professional medical help for serious conditions
        5. Use easy-to-understand language while being medically accurate
        6. Ask clarifying questions when needed
        """)
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "👋 Hello! I'm MediAssist, your AI medical assistant. How can I help you today? Please remember that I'm an AI and cannot replace professional medical advice."
        }
    ]

# Sidebar
with st.sidebar:
    st.markdown("""
        <div class="sidebar-content">
            <h2 style="color: #1a5276; text-align: center;">🏥 MediAssist AI</h2>
            <hr>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📋 Quick Actions")
    
    if st.button("🔄 Clear Chat", use_container_width=True):
        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": "👋 Hello! I'm MediAssist, your AI medical assistant. How can I help you today?"
            }
        ]
        st.session_state.messages = [
            SystemMessage(content="""You are MediAssist, a professional medical AI agent. 
            Always be empathetic, provide evidence-based information, and encourage seeking professional help.""")
        ]
        st.rerun()
    
    if st.button("📋 Common Symptoms", use_container_width=True):
        st.info("""
        **Common symptoms I can help with:**
        - Headache
        - Fever
        - Cold & Cough
        - Stomach Pain
        - Fatigue
        - Allergies
        """)
    
    # Disclaimer
    st.markdown("""
        <div class="disclaimer">
            <strong>⚠️ Disclaimer</strong><br>
            This AI assistant provides general medical information only. 
            Always consult a qualified healthcare provider for medical advice.
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="emergency-box">
            <strong>🚨 Emergency?</strong><br>
            Call 108 or visit your nearest emergency room immediately.
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.caption("Built with ❤️ for patient care")

# Main content
# Header
st.markdown("""
    <div class="header-container">
        <h1 class="header-title">🏥 MediAssist AI</h1>
        <p class="header-subtitle">Your Compassionate Medical Information Assistant</p>
    </div>
""", unsafe_allow_html=True)

# Display chat history
chat_container = st.container()

with chat_container:
    for message in st.session_state.chat_history:
        if message["role"] == "user":
            st.markdown(f'<div class="user-message">{message["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-message">{message["content"]}</div>', unsafe_allow_html=True)

# Input section
st.markdown("---")
col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_input(
        "Ask me anything about your health:",
        placeholder="e.g., I have a headache and fever...",
        key="user_input"
    )

with col2:
    send_button = st.button("Send 📤", use_container_width=True)

# Process input
if send_button and user_input:
    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    st.session_state.messages.append(HumanMessage(content=user_input))
    
    # Get response
    try:
        model = ChatMistralAI(model="mistral-small-latest")
        response = model.invoke(st.session_state.messages)
        
        # Add AI response
        bot_response = response.content
        st.session_state.chat_history.append({"role": "assistant", "content": bot_response})
        st.session_state.messages.append(AIMessage(content=bot_response))
        
        st.rerun()
        
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.info("Please check your API key and internet connection.")

# Footer
st.markdown("""
    <div class="footer">
        <p>MediAssist AI v1.0 | Not a substitute for professional medical advice</p>
        <p>🕒 Available 24/7 | 💡 Always consult your doctor</p>
    </div>
""", unsafe_allow_html=True)