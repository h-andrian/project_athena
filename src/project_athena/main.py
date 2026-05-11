import argparse
import time
# Mengimpor komponen OOP yang sudah kita bangun di Chapter 8
from project_athena.pipeline_oop import CSVDataLoader, TensorTransformer, AthenaPipeline

def setup_cli_parser() -> argparse.ArgumentParser:
    """
    Fungsi ini membangun 'remot kontrol' untuk program kita.
    Kita mendefinisikan tombol-tombol (argumen) apa saja yang bisa ditekan
    oleh user dari terminal Linux.
    """
    # 1. Membuat objek parser (mesin pembaca argumen terminal)
    parser = argparse.ArgumentParser(
        description="🚀 Project Athena: MLOps Data to Tensor Pipeline"
    )
    
    # 2. Menambahkan tombol --input (WAJIB diisi)
    # Gunakan argumen ini untuk menentukan file CSV mana yang mau diproses.
    parser.add_argument(
        "--input", 
        type=str, 
        required=True, 
        help="Jalur (path) menuju file CSV raw yang ingin diproses."
    )
    
    # 3. Menambahkan tombol --batch-size (OPSIONAL, default: 10000)
    # Gunakan untuk menyesuaikan beban RAM server.
    parser.add_argument(
        "--batch-size", 
        type=int, 
        default=10000, 
        help="Jumlah baris data yang diproses per rombongan (batch)."
    )
    
    # 4. Menambahkan tombol --max-len (OPSIONAL, default: 32)
    # Gunakan untuk menentukan panjang Tensor teks.
    parser.add_argument(
        "--max-len", 
        type=int, 
        default=32, 
        help="Batas maksimal panjang karakter untuk representasi Tensor."
    )
    
    return parser

def main():
    """Fungsi utama yang akan dieksekusi saat program dijalankan."""
    # 1. Membaca tombol yang ditekan user di terminal
    parser = setup_cli_parser()
    args = parser.parse_args()
    
    print("=" * 50)
    print("🚀 MEMULAI ATHENA PIPELINE (CLI MODE)")
    print(f"📁 Target File  : {args.input}")
    print(f"📦 Batch Size   : {args.batch_size:,}")
    print(f"📏 Max Tensor   : {args.max_len}")
    print("=" * 50)
    
    start_time = time.time()
    
    try:
        # 2. Inisialisasi Objek (Sama seperti Chapter 8, tapi nilainya dinamis dari terminal)
        loader_obj = CSVDataLoader(file_path=args.input)
        transformer_obj = TensorTransformer(max_length=args.max_len)
        
        # 3. Merakit Pipeline (Dependency Injection)
        pipeline = AthenaPipeline(
            data_loader=loader_obj, 
            transformer=transformer_obj, 
            batch_size=args.batch_size
        )
        
        # 4. Eksekusi
        batch_count = 0
        total_rows = 0
        
        for batch_tensor in pipeline.generate_batches():
            batch_count += 1
            total_rows += len(batch_tensor)
            
            # Kita cetak hanya 2 batch pertama sebagai bukti visual
            if batch_count <= 2:
                print(f"   [CHECK] Batch {batch_count} Diterima | Bentuk Tensor: {batch_tensor.shape}")
                
        # 5. Laporan Selesai
        end_time = time.time()
        print("-" * 50)
        print(f"✅ SUKSES! Memproses {total_rows:,} baris menjadi {batch_count:,} batch.")
        print(f"⏱️ Waktu Eksekusi: {end_time - start_time:.2f} detik.")
        
    except FileNotFoundError as e:
        # Menangani error jika user salah mengetik nama file di terminal
        print(f"\n❌ ERROR: {e}")
    except Exception as e:
        # Menangkap error tak terduga lainnya agar program tidak mati jelek
        print(f"\n❌ SYSTEM FAILURE: {e}")

# Blok ini memastikan main() hanya berjalan jika file ini dipanggil langsung
if __name__ == "__main__":
    main()