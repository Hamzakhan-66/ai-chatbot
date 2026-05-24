import streamlit as st
from core.client import LLMClient
from core.orchestrator import Orchestrator

# PAGE CONFIG
st.set_page_config(
    page_title="Advanced AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# CUSTOM CSS
st.markdown(
    """
    <style>
    .main {
        background-color: #0E1117;
        color: white;
    }

    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 10px;
    }

    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #00FFAA;
    }

    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "assistant" not in st.session_state:
    llm = LLMClient()
    st.session_state.assistant = Orchestrator(llm)

assistant = st.session_state.assistant

# HEADER
st.markdown('<div class="title">🤖 Advanced AI Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Groq Powered Modular Agentic AI System</div>', unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:

    st.title("⚡ Features")

    st.markdown("""
    ### Enabled Modules

    - ✅ Groq AI
    - ✅ Notes System
    - ✅ Todo Manager
    - ✅ Calculator
    - ✅ Story Generator
    - ✅ Memory System
    - ✅ Vector Search
    - ✅ Domain Expert
    - ✅ Multilingual Support
    """)

    st.divider()

    st.subheader("🧠 Example Commands")

    st.code("""
add task learn langchain
show tasks
add note Groq is super fast
show notes
10 + 20
write story about cyberpunk city
""")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# CHAT HISTORY
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# INPUT
prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = st.session_state.assistant.run(prompt)
            except Exception as e:
                response = f"Error: {e}"

            st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()