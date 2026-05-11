import csv
import time
import tracemalloc # Library bawaan Python untuk melacak konsumsi RAM

def load_data_naively(file_path: str):
    """
    Fungsi naif untuk membaca CSV. 
    Membaca SEMUA data dari harddisk dan memindahkannya ke RAM.
    """
    print(f"🚀 Memulai pemuatan data naif dari {file_path}...")
    
    # 1. Mulai merekam penggunaan memori RAM
    tracemalloc.start()
    start_time = time.time()
    
    # ❌ KESALAHAN FATAL: 
    # Menyiapkan satu wadah (List) raksasa di RAM untuk menampung semua baris.
    # Ini adalah contoh Space Complexity O(N).
    dataset_in_memory = [] 
    
    try:
        # Membuka file CSV dari harddisk
        with open(file_path, mode='r', encoding='utf-8') as file:
            # csv.DictReader akan mengubah setiap baris CSV menjadi Dictionary Python
            reader = csv.DictReader(file)
            
            for i, row in enumerate(reader):
                # Data dipindah dari harddisk -> masuk ke wadah RAM
                dataset_in_memory.append(row)
                
                # Kita pantau detak jantung RAM setiap 500.000 baris
                if (i + 1) % 500_000 == 0:
                    current_mem, _ = tracemalloc.get_traced_memory()
                    # Konversi byte ke Megabyte (MB) agar mudah dibaca
                    print(f"⏳ Membaca {i + 1:,} baris | RAM terpakai: {current_mem / 10**6:.2f} MB")
                    
    except MemoryError:
        # Jika RAM komputer Anda benar-benar habis, Python akan melempar error ini
        print("\n💥 BENCANA: Out Of Memory (OOM)! RAM Anda tidak kuat.")
    except KeyboardInterrupt:
        # Menangkap jika Anda menekan Ctrl+C karena komputer mulai hang
        print("\n🛑 Eksekusi dihentikan paksa oleh user.")
        
    end_time = time.time()
    
    # Mengambil laporan puncak (Peak) penggunaan memori selama fungsi ini berjalan
    _, peak_mem = tracemalloc.get_traced_memory()
    
    print("\n=== 📊 LAPORAN AKHIR (PENDEKATAN NAIF) ===")
    print(f"Total baris yang berhasil masuk RAM: {len(dataset_in_memory):,}")
    print(f"Puncak Memori (Peak RAM) yang terkuras: {peak_mem / 10**6:.2f} MB")
    print(f"Waktu Eksekusi: {end_time - start_time:.2f} detik")
    
    # Menghentikan pelacakan memori
    tracemalloc.stop()
    
    return dataset_in_memory

if __name__ == "__main__":
    # Path menuju file 2.5 juta baris yang kita buat di Chapter 4
    FILE_TARGET = "data/raw/raw_queries.csv"
    
    print("⚠️ PERINGATAN: Script ini akan mencoba menyedot RAM secara brutal.")
    print("Jika komputer/WSL Anda freeze, segera tekan Ctrl + C di terminal.")
    print("-" * 50)
    
    load_data_naively(FILE_TARGET)