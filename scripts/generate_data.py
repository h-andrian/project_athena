import csv
import uuid
import random
import os
from datetime import datetime, timedelta

# ==========================================
# KONFIGURASI DATA
# ==========================================
# Kita targetkan 2.5 Juta baris. Ini akan menghasilkan file sekitar 500MB - 1GB
# Cukup untuk membuat script naif (di Chapter 5 nanti) menangis kehabisan RAM.
TOTAL_ROWS = 2_500_000 
BATCH_SIZE = 100_000 # Kita tulis ke file setiap 100 ribu baris agar RAM aman
OUTPUT_FILE = "data/raw/raw_queries.csv"

# Kumpulan kata dummy untuk merakit kalimat acak
WORDS = ["error", "server", "login", "failed", "timeout", "latency", 
         "database", "query", "user", "authentication", "api", "endpoint", 
         "crash", "reboot", "success", "token", "expired", "billing", "upgrade"]
TIERS = ["Free", "Pro", "Enterprise"]

def generate_random_sentence():
    """Merakit 10-20 kata acak menjadi satu kalimat panjang."""
    length = random.randint(10, 20)
    return " ".join(random.choices(WORDS, k=length))

def generate_massive_csv():
    print(f"🚀 Memulai generasi {TOTAL_ROWS:,} baris data...")
    print(f"📁 Target file: {OUTPUT_FILE}")
    
    # Memastikan folder target ada
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    
    start_time = datetime.now()
    
    # Membuka file dalam mode 'w' (write). 
    # newline='' mencegah spasi ganda antar baris di Windows/WSL
    with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Menulis Header (Judul Kolom)
        writer.writerow(["query_id", "timestamp", "user_tier", "raw_query"])
        
        batch = []
        for i in range(1, TOTAL_ROWS + 1):
            # 1. Generate Data per Baris
            query_id = str(uuid.uuid4())
            # Memundurkan waktu secara acak agar log terlihat natural
            timestamp = (datetime.now() - timedelta(minutes=random.randint(1, 100000))).isoformat()
            tier = random.choice(TIERS)
            query = generate_random_sentence()
            
            # Masukkan ke penampung (batch)
            batch.append([query_id, timestamp, tier, query])
            
            # 2. Flush ke Harddisk jika batch sudah penuh (Menghindari OOM pada generator)
            if i % BATCH_SIZE == 0:
                writer.writerows(batch)
                batch.clear() # Kosongkan memori RAM
                print(f"✅ Progress: {i:,} / {TOTAL_ROWS:,} baris tertulis...")
                
        # Menulis sisa data yang tidak genap 100.000
        if batch:
            writer.writerows(batch)

    end_time = datetime.now()
    print(f"🎉 Selesai dalam {(end_time - start_time).total_seconds():.2f} detik!")

if __name__ == "__main__":
    generate_massive_csv()