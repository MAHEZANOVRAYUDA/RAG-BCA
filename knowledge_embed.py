"""
knowledge_embed.py
Membaca data_knowledge.csv, membuat embedding, dan menyimpan ke TiDB.
Jalankan script ini SEKALI setelah mengisi atau mengubah data_knowledge.csv.

Cara pakai:
    python knowledge_embed.py
"""

import json
import os

import mysql.connector
import pandas as pd
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

# ─────────────────────────────────────────────────────────────
# KONFIGURASI
# ─────────────────────────────────────────────────────────────
load_dotenv()  # Membaca file .env di folder yang sama

DB_HOST     = os.getenv("DB_HOST",     "gateway01.ap-southeast-1.prod.aws.tidbcloud.com")
DB_PORT     = int(os.getenv("DB_PORT", "4000"))
DB_USER     = os.getenv("DB_USER",     "3xN3pXGdHsuPm9k.root")
DB_PASS     = os.getenv("DB_PASS",     "JvNA03kUJUGOMJ1I")
DB_NAME     = os.getenv("DB_NAME",     "RAG")
SSL_CA_PATH = os.getenv("SSL_CA_PATH", r"E:\PROJECT AI\RAG_TIDB\isrgrootx1.pem")
CSV_PATH    = os.path.join(os.path.dirname(__file__), "data_knowledge.csv")

# ─────────────────────────────────────────────────────────────
# VALIDASI FILE
# ─────────────────────────────────────────────────────────────
print(f"📄 Path CSV        : {CSV_PATH}")
print(f"🔒 Sertifikat SSL  : {SSL_CA_PATH}")
print(f"🔒 SSL ada         : {os.path.exists(SSL_CA_PATH)}")

if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"File CSV tidak ditemukan: {CSV_PATH}")

# ─────────────────────────────────────────────────────────────
# LOAD MODEL EMBEDDING
# ─────────────────────────────────────────────────────────────
print("\n⏳ Memuat model embedding BAAI/bge-m3...")
embedder = SentenceTransformer("BAAI/bge-m3")
print("✅ Model berhasil dimuat.\n")

# ─────────────────────────────────────────────────────────────
# KONEKSI DATABASE
# ─────────────────────────────────────────────────────────────
print("🔌 Menghubungkan ke database TiDB...")
try:
    db = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME,
        ssl_ca=SSL_CA_PATH,
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        connection_timeout=10,
    )
    print("✅ Koneksi database berhasil!\n")
except mysql.connector.Error as err:
    print(f"❌ Gagal koneksi ke database: {err}")
    raise

cursor = db.cursor()

# ─────────────────────────────────────────────────────────────
# INISIALISASI TABEL
# ─────────────────────────────────────────────────────────────
print("🏗️  Memastikan tabel 'documents' tersedia...")
try:
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id        INT AUTO_INCREMENT PRIMARY KEY,
            text      TEXT,
            embedding VECTOR<FLOAT>(1024)
        )
    """)
    print("✅ Tabel berhasil diperiksa / dibuat.")

    cursor.execute("TRUNCATE TABLE documents")
    print("🗑️  Tabel berhasil dikosongkan (mencegah duplikasi).\n")
except mysql.connector.Error as err:
    print(f"❌ Error pada inisialisasi tabel: {err}")
    raise

# ─────────────────────────────────────────────────────────────
# BACA DATA DAN MASUKKAN KE DATABASE
# ─────────────────────────────────────────────────────────────
print(f"📖 Membaca data dari: {CSV_PATH}")
df = pd.read_csv(CSV_PATH)
total = len(df)
print(f"   Ditemukan {total} baris data.\n")

success_count = 0
fail_count = 0

for index, row in df.iterrows():
    text = f"{row['question']} {row['answer']}"
    try:
        embedding_list = embedder.encode(text).tolist()
        embedding_str  = json.dumps(embedding_list)

        cursor.execute(
            "INSERT INTO documents (text, embedding) VALUES (%s, %s)",
            (text, embedding_str),
        )
        success_count += 1
        print(f"  ✅ [{index+1:>3}/{total}] Berhasil")

    except Exception as exc:
        fail_count += 1
        print(f"  ❌ [{index+1:>3}/{total}] Gagal — {exc}")

# ─────────────────────────────────────────────────────────────
# COMMIT DAN TUTUP
# ─────────────────────────────────────────────────────────────
db.commit()
cursor.close()
db.close()

print(f"\n{'='*50}")
print(f"✅ Selesai! Berhasil: {success_count} | Gagal: {fail_count}")
print(f"{'='*50}")