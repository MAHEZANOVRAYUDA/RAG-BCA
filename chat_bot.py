"""
chat_bot.py
Core RAG logic: embedding, vector search, and LLM generation.
Credentials are loaded securely from .streamlit/secrets.toml.
"""

import json
import sys
import mysql.connector
import ollama
import streamlit as st

from sentence_transformers import SentenceTransformer


# ─────────────────────────────────────────────────────────────
# CONFIGURATION  (dibaca dari .streamlit/secrets.toml)
# ─────────────────────────────────────────────────────────────
def _get_cfg(key: str) -> str:
    """Ambil konfigurasi dari Streamlit secrets atau raise error."""
    try:
        return st.secrets[key]
    except KeyError:
        raise RuntimeError(
            f"Konfigurasi '{key}' tidak ditemukan di .streamlit/secrets.toml"
        )


# ─────────────────────────────────────────────────────────────
# CACHED RESOURCES  (di-load sekali, tidak berulang)
# ─────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner="⏳ Memuat model AI pertama kali (±30 detik)...")
def load_embedder() -> SentenceTransformer:
    """Load model embedding BAAI/bge-m3 (di-cache selamanya selama sesi berjalan)."""
    return SentenceTransformer("BAAI/bge-m3")


@st.cache_resource(show_spinner="🔌 Menghubungkan ke database...")
def get_db_connection():
    """Buat koneksi ke TiDB (di-cache agar tidak reconnect setiap pesan)."""
    try:
        conn = mysql.connector.connect(
            host=_get_cfg("DB_HOST"),
            port=int(_get_cfg("DB_PORT")),
            user=_get_cfg("DB_USER"),
            password=_get_cfg("DB_PASS"),
            database=_get_cfg("DB_NAME"),
            ssl_ca=_get_cfg("SSL_CA_PATH"),
            ssl_verify_cert=True,
            ssl_verify_identity=True,
            connection_timeout=10,
        )
        return conn
    except mysql.connector.Error as err:
        st.error(f"❌ Gagal terhubung ke database: {err}")
        raise


# ─────────────────────────────────────────────────────────────
# CORE RAG FUNCTIONS
# ─────────────────────────────────────────────────────────────
def retrieve_context(question: str, top_k: int = 3) -> str:
    """
    Embed pertanyaan pengguna, lalu cari dokumen paling relevan
    menggunakan VEC_COSINE_DISTANCE di TiDB.
    """
    try:
        embedder = load_embedder()
        conn = get_db_connection()

        # Pastikan koneksi masih aktif (reconnect jika putus)
        if not conn.is_connected():
            conn.reconnect(attempts=3, delay=2)

        embedding_list = embedder.encode(question).tolist()
        embedding_str = json.dumps(embedding_list)

        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT text, VEC_COSINE_DISTANCE(embedding, %s) AS distance
            FROM documents
            ORDER BY distance ASC
            LIMIT %s
        """
        cursor.execute(query, (embedding_str, top_k))
        results = cursor.fetchall()
        cursor.close()

        if not results:
            return "Tidak ada konteks yang relevan ditemukan."

        context = "\n- ".join([row["text"] for row in results])
        return context

    except Exception as exc:
        return f"⚠️ Gagal mengambil konteks: {exc}"


def generate_answer_stream(question: str, context: str):
    """
    Kirim konteks + pertanyaan ke Ollama dan yield token secara streaming.
    """
    ollama_model = _get_cfg("OLLAMA_MODEL")

    system_prompt = f"""Anda adalah asisten virtual (AI Chatbot) resmi Bank Central Asia (BCA) yang bernama VIRA.
Jawab pertanyaan nasabah dengan RAMAH, INFORMATIF, dan menggunakan Bahasa Indonesia yang baik dan benar.
Gunakan KONTEKS di bawah sebagai sumber utama jawaban.
Jika jawaban tidak ada di KONTEKS, katakan bahwa Anda belum memiliki informasi tersebut dan sarankan nasabah menghubungi Halo BCA di 1500888 atau mengunjungi website resmi www.bca.co.id.

KONTEKS PENGETAHUAN:
- {context}
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]

    try:
        stream = ollama.chat(model=ollama_model, messages=messages, stream=True)
        for chunk in stream:
            token = chunk["message"]["content"]
            yield token
    except Exception as exc:
        yield f"\n\n⚠️ **Error koneksi ke Ollama**: {exc}\n\nPastikan:\n1. Ollama sudah dijalankan.\n2. Model `{ollama_model}` sudah tersedia (`ollama pull {ollama_model}`)."