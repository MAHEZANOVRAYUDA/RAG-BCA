# RAG-BCA

Aplikasi Chatbot RAG (Retrieval-Augmented Generation) untuk Bank Central Asia (BCA), dibangun dengan Streamlit, Ollama LLM, dan TiDB sebagai vector DB.

## Fitur Utama

- Antarmuka web Streamlit tematik BCA
- Pencarian konteks berbasis embedding 
- TiDB Vector DB untuk retrieval dokumen
- LLM Ollama (model `llama3.2:1b` atau `llama3:latest`) untuk respons natural bahasa Indonesia
- Streaming response token-by-token
- Riwayat chat pengguna dari session state
- Tombol reset obrolan

## Struktur Proyek

- `app.py`: UI Streamlit + logika chat
- `chat_bot.py`: core RAG (embedding > search > Ollama chat)
- `knowledge_embed.py`: generate embedding data (opsional)
- `generate_data.py`: buat dataset awal (opsional)
- `data_knowledge.csv`: data pengetahuan contoh
- `.streamlit/config.toml`: konfigurasi Streamlit
- `.streamlit/secrets.toml`: rahasia DB + model settings
- `requirements.txt`: daftar dependensi

## Prasyarat

- Python 3.10+
- [Streamlit](https://streamlit.io)
- [Ollama](https://ollama.com) sudah terpasang dan dijalankan
- Model Ollama: `llama3.2:1b` (atau `llama3:latest`)
- Akses internet (untuk model & Google Fonts di CSS)
- Akun/cluster TiDB dengan kredensial valid
- SSL CA file (`isrgrootx1.pem`)

## Instalasi

```bash
cd "e:\PROJECT AI\RAG_TIDB"
python -m venv .env
.\.env\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

## Konfigurasi

1. Salin template secrets:
   - `.streamlit/secrets.toml`
2. Isi dengan kredensial Anda:

```toml
DB_HOST = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com"
DB_PORT = 4000
DB_USER = "<username>"
DB_PASS = "<password>"
DB_NAME = "RAG"
SSL_CA_PATH = "E:/PROJECT AI/RAG_TIDB/isrgrootx1.pem"
OLLAMA_MODEL = "llama3.2:1b"
```

3. Pastikan Streamlit config valid `.streamlit/config.toml`.

## Jalankan

1. Jalankan Ollama:

```bash
ollama serve
```

2. Pastikan model ada:

```bash
ollama list
ollama pull llama3.2:1b
```

3. Jalankan aplikasi Streamlit:

```bash
streamlit run app.py
```

Buka http://localhost:8501

## Troubleshooting

- Error `model not found`: jalankan `ollama pull <model>`
- Error `Ollama unavailable`: pastikan `ollama serve` jalan dan port 11434 tidak terblokir
- Error TiDB connection: periksa kredensial di `.streamlit/secrets.toml` dan `SSL_CA_PATH`
- Jika `streamlit` error tentang config TOML: periksa sintaks di `.streamlit/config.toml`

## Pengembangan

- Standar penulisan Python: PEP8
- Boleh tambahkan support model fallback di `chat_bot.py`
- Untuk production: gunakan env var untuk kredensial, non-hardcode

## Lisensi

MIT License
