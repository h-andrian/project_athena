import csv
import time
import tracemalloc

def stream_csv_data(file_path: str):
    """
    GENERATOR FUNCTION: Membaca CSV baris demi baris tanpa menumpuknya di RAM.
    Kata kunci 'yield' mengubah fungsi ini menjadi pabrik data yang bekerja 
    hanya jika diminta.
    """
    # Membuka file dari harddisk
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        # Loop ini tidak menyimpan data ke dalam List!
        for row in reader:
            # 'yield' berarti: "Ini data satu baris. Saya jeda dulu ya kerjaannya. 
            # Silakan kamu proses data ini di tempat lain. Kalau sudah selesai, 
            # panggil saya lagi untuk baris berikutnya."
            yield row

def process_data_efficiently(file_path: str):
    """
    Fungsi utama untuk memproses data dari generator dan menggunakan Hash Map.
    """
    print(f"🚀 Memulai pemrosesan EFISIEN (O(1) Space) dari {file_path}...")
    
    # 1. Mulai merekam penggunaan memori RAM
    tracemalloc.start()
    start_time = time.time()
    
    # 2. Inisialisasi Hash Map (Dictionary)
    # Kita menggunakan Hash Map untuk menghitung total masing-masing tier user.
    # Mencari/mengupdate key di Dictionary memiliki kecepatan O(1) (Sangat Cepat).
    tier_counts = {
        "Free": 0,
        "Pro": 0,
        "Enterprise": 0
    }
    
    # 3. Memanggil Generator
    # 'data_stream' ini BUKAN list yang berisi 2.5 juta data.
    # Ini hanyalah sebuah "pipa" yang terhubung ke file CSV.
    data_stream = stream_csv_data(file_path)
    
    processed_count = 0
    
    # 4. Memproses Data Melalui Pipa (Satu per Satu)
    for row in data_stream:
        # Mengambil nilai tier dari baris saat ini
        current_tier = row["user_tier"]
        
        # Hash Map Lookup (O(1) Time Complexity): 
        # Menambah hitungan tanpa perlu mencari menggunakan if-else panjang
        if current_tier in tier_counts:
            tier_counts[current_tier] += 1
            
        processed_count += 1
        
        # Memantau RAM setiap 500.000 baris
        if processed_count % 500_000 == 0:
            current_mem, _ = tracemalloc.get_traced_memory()
            # Anda akan takjub melihat angka RAM ini dibanding Chapter 5
            print(f"⏳ Memproses {processed_count:,} baris | RAM terpakai: {current_mem / 10**6:.4f} MB")
            
    end_time = time.time()
    _, peak_mem = tracemalloc.get_traced_memory()
    
    print("\n=== 📊 LAPORAN AKHIR (PENDEKATAN GENERATOR) ===")
    print(f"Total baris diproses : {processed_count:,}")
    print(f"Hasil Hash Map (Tier): {tier_counts}")
    print(f"Puncak Memori (Peak) : {peak_mem / 10**6:.4f} MB  <-- BUKTIKAN ANGKA INI!")
    print(f"Waktu Eksekusi       : {end_time - start_time:.2f} detik")
    
    tracemalloc.stop()

if __name__ == "__main__":
    # Path menuju file 2.5 juta baris kita
    FILE_TARGET = "data/raw/raw_queries.csv"
    
    print("✅ Menjalankan Pipeline Anti-OOM...")
    print("-" * 50)
    process_data_efficiently(FILE_TARGET)