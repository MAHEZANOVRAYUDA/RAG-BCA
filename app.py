"""
app.py
Aplikasi Chatbot RAG Bank Central Asia (BCA) berbasis Streamlit.
Jalankan dengan: streamlit run app.py
"""

import streamlit as st
from chat_bot import retrieve_context, generate_answer_stream

# ─────────────────────────────────────────────────────────────
# KONFIGURASI HALAMAN
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="BCA Virtual Assistant",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS — TEMA BCA
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Import Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Header Bar ── */
.bca-header {
    background: linear-gradient(135deg, #003D7A 0%, #005AAA 60%, #0072D6 100%);
    padding: 1.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1rem;
    box-shadow: 0 4px 20px rgba(0, 90, 170, 0.3);
}
.bca-header h1 {
    color: #FFFFFF !important;
    font-size: 1.6rem;
    font-weight: 700;
    margin: 0;
}
.bca-header p {
    color: #C8DEFF !important;
    font-size: 0.85rem;
    margin: 0;
}
.bca-logo-text {
    font-size: 2.4rem;
}

/* ── Chat Container ── */
.chat-container {
    max-height: 62vh;
    overflow-y: auto;
    padding: 0 0.5rem;
    scroll-behavior: smooth;
}

/* ── Pesan Pengguna ── */
.user-bubble {
    display: flex;
    justify-content: flex-end;
    margin: 0.6rem 0;
}
.user-bubble-inner {
    background: linear-gradient(135deg, #005AAA, #0072D6);
    color: #FFFFFF;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 72%;
    font-size: 0.92rem;
    line-height: 1.5;
    box-shadow: 0 2px 10px rgba(0,90,170,0.25);
    word-wrap: break-word;
}

/* ── Pesan Bot ── */
.bot-bubble {
    display: flex;
    justify-content: flex-start;
    align-items: flex-start;
    gap: 0.6rem;
    margin: 0.6rem 0;
}
.bot-avatar {
    background: linear-gradient(135deg, #003D7A, #005AAA);
    color: #FFFFFF;
    border-radius: 50%;
    min-width: 36px;
    height: 36px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    box-shadow: 0 2px 8px rgba(0,90,170,0.3);
    margin-top: 2px;
}
.bot-bubble-inner {
    background: #F0F5FF;
    color: #1A1A2E;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    max-width: 72%;
    font-size: 0.92rem;
    line-height: 1.6;
    border: 1px solid #D6E8FF;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    word-wrap: break-word;
}

/* ── Divider ── */
.divider {
    border: none;
    border-top: 1px solid #E8F0FC;
    margin: 1rem 0;
}

/* ── Suggestion Chips ── */
.chip-container {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 1rem;
}
.chip {
    background: #E8F0FC;
    color: #005AAA;
    padding: 0.4rem 0.9rem;
    border-radius: 20px;
    font-size: 0.82rem;
    font-weight: 500;
    cursor: pointer;
    border: 1px solid #C8DEFF;
    transition: all 0.2s;
}
.chip:hover {
    background: #005AAA;
    color: #FFFFFF;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #003D7A 0%, #005AAA 100%);
}
section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}
section[data-testid="stSidebar"] .stButton>button {
    background: rgba(255,255,255,0.15) !important;
    border: 1px solid rgba(255,255,255,0.3) !important;
    color: #FFFFFF !important;
    border-radius: 8px;
    width: 100%;
    transition: all 0.2s;
}
section[data-testid="stSidebar"] .stButton>button:hover {
    background: rgba(255,255,255,0.3) !important;
}

/* ── Input Box ── */
.stChatInput textarea {
    border-radius: 12px !important;
    border: 2px solid #C8DEFF !important;
    font-family: 'Inter', sans-serif !important;
}
.stChatInput textarea:focus {
    border-color: #005AAA !important;
    box-shadow: 0 0 0 3px rgba(0,90,170,0.15) !important;
}

/* ── Status Badge ── */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.3rem 0.7rem;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
}
.status-online {
    background: #E8F5E9;
    color: #2E7D32;
}
.status-offline {
    background: #FFEBEE;
    color: #C62828;
}

/* ── Scrollbar custom ── */
.chat-container::-webkit-scrollbar { width: 5px; }
.chat-container::-webkit-scrollbar-track { background: #F0F5FF; }
.chat-container::-webkit-scrollbar-thumb { background: #A4C2F4; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# SESSION STATE — Riwayat Percakapan
# ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "ollama_status" not in st.session_state:
    st.session_state.ollama_status = "unknown"

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏦 BCA Virtual Assistant")
    st.markdown("---")
    
    st.markdown("### 📋 Tentang Aplikasi")
    st.markdown(
        "Chatbot ini menggunakan teknologi **RAG (Retrieval-Augmented Generation)** "
        "yang mengambil informasi dari basis data pengetahuan BCA secara real‑time."
    )
    st.markdown("---")

    st.markdown("### ⚙️ Teknologi")
    st.markdown("""
- 🧠 **LLM** : Ollama (Llama 3.2 1B)
- 🔍 **Vector DB** : TiDB Cloud
- 📐 **Embedding** : BAAI/bge-m3
- 🚀 **Framework** : Streamlit
    """)
    st.markdown("---")

    st.markdown("### 📞 Halo BCA")
    st.markdown("Butuh bantuan lebih lanjut?")
    st.markdown("""
- 📱 **1500888**
- 💬 **Whatsapp**: +62 811 1500 998
- 🌐 **[www.bca.co.id](https://www.bca.co.id)**
    """)
    st.markdown("---")

    if st.button("🗑️ Hapus Riwayat Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ─────────────────────────────────────────────────────────────
# HEADER UTAMA
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="bca-header">
    <div class="bca-logo-text">🏦</div>
    <div>
        <h1>BCA Virtual Assistant</h1>
        <p>Selamat datang, Nasabah! Saya siap membantu pertanyaan Anda seputar layanan BCA.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# PERTANYAAN SARAN (Chips)
# ─────────────────────────────────────────────────────────────
SUGGESTION_QUESTIONS = [
    "Apa itu myBCA?",
    "Bagaimana cara tarik tunai tanpa kartu?",
    "Kapan BCA didirikan?",
    "Apa itu KPR BCA?",
    "Berapa nomor Halo BCA?",
    "Apa keunggulan Flazz BCA?",
]

if not st.session_state.messages:
    st.markdown("#### 💡 Pertanyaan Populer Nasabah")
    cols = st.columns(3)
    for i, q in enumerate(SUGGESTION_QUESTIONS):
        with cols[i % 3]:
            if st.button(q, key=f"chip_{i}", use_container_width=True):
                st.session_state.messages.append({"role": "user", "content": q})
                st.rerun()

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# TAMPILKAN RIWAYAT CHAT
# ─────────────────────────────────────────────────────────────
chat_placeholder = st.container()
with chat_placeholder:
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"""
            <div class="user-bubble">
                <div class="user-bubble-inner">{message["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="bot-bubble">
                <div class="bot-avatar">🤖</div>
                <div class="bot-bubble-inner">{message["content"]}</div>
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# INPUT PENGGUNA
# ─────────────────────────────────────────────────────────────
user_input = st.chat_input("💬 Tanyakan sesuatu tentang layanan BCA...")

if user_input:
    # Simpan pesan pengguna
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Tampilkan pesan pengguna segera
    st.markdown(f"""
    <div class="user-bubble">
        <div class="user-bubble-inner">{user_input}</div>
    </div>
    """, unsafe_allow_html=True)

    # Retrieve konteks dari database
    with st.spinner("🔍 Mencari informasi yang relevan..."):
        context = retrieve_context(user_input, top_k=3)

    # Generate jawaban dari Ollama dengan streaming
    st.markdown("""
    <div class="bot-bubble">
        <div class="bot-avatar">🤖</div>
    """, unsafe_allow_html=True)

    response_placeholder = st.empty()
    full_response = ""

    for token in generate_answer_stream(user_input, context):
        full_response += token
        # Tampilkan response yang terus bertambah
        response_placeholder.markdown(f"""
        <div class="bot-bubble-inner">{full_response}▌</div>
        """, unsafe_allow_html=True)

    # Tampilkan respons final (tanpa kursor)
    response_placeholder.markdown(f"""
    <div class="bot-bubble-inner">{full_response}</div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Simpan ke riwayat
    st.session_state.messages.append({"role": "assistant", "content": full_response})
