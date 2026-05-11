import torch
import time
# KITA MEMANGGIL KODE KITA SENDIRI! Ini dimungkinkan berkat pyproject.toml dan pip install -e .
from project_athena.efficient_loader import stream_csv_data

def text_to_tensor(text: str, max_length: int = 32) -> torch.Tensor:
    """
    Mengubah teks tunggal menjadi PyTorch Tensor 1D.
    Pendekatan: Mengubah karakter menjadi nilai ASCII, lalu dipotong/ditambah 
    agar panjangnya persis sama dengan 'max_length'.
    """
    # 1. Mengubah karakter menjadi angka integer ASCII (hanya ambil sampai max_length)
    # Contoh: "API" -> [65, 80, 73]
    numeric_values = [ord(char) for char in text[:max_length]]
    
    # 2. Padding (Penyeragaman Ukuran)
    # Model ML mewajibkan ukuran input yang tetap (fixed-size). 
    # Jika teks kurang dari max_length, kita isi sisanya dengan angka 0.
    padding_length = max_length - len(numeric_values)
    numeric_values.extend([0] * padding_length)
    
    # 3. Konversi ke Tensor
    # Kita menggunakan dtype=torch.float32 karena operasi Neural Network 
    # (seperti perkalian bobot/weights) mewajibkan tipe data float (desimal).
    return torch.tensor(numeric_values, dtype=torch.float32)

def generate_tensor_batches(file_path: str, batch_size: int = 1000):
    """
    GENERATOR FUNCTION: Mengambil data stream, mengubahnya ke Tensor, 
    dan menggabungkannya menjadi rombongan (Batch) Tensor 2D.
    """
    # Membuka pipa aliran data dari file loader kita di Chapter 6
    data_stream = stream_csv_data(file_path)
    
    current_batch = []
    
    for row in data_stream:
        # Mengambil nilai teks dari kolom 'raw_query'
        raw_text = row["raw_query"]
        
        # Ubah teks jadi Tensor 1D
        tensor_1d = text_to_tensor(raw_text)
        current_batch.append(tensor_1d)
        
        # Jika keranjang rombongan (batch) sudah penuh sesuai BATCH_SIZE
        if len(current_batch) == batch_size:
            # torch.stack akan menumpuk List berisi Tensor 1D menjadi satu Tensor 2D raksasa
            # Contoh: 1000 baris Tensor 1D berukuran 32, menjadi Tensor 2D berukuran [1000, 32]
            batch_tensor_2d = torch.stack(current_batch)
            
            # Kirim batch ini untuk diproses, lalu jeda (yield)
            yield batch_tensor_2d
            
            # Kosongkan keranjang untuk rombongan berikutnya (PENTING AGAR TIDAK OOM!)
            current_batch.clear()
            
    # Mengeksekusi sisa data yang mungkin tidak genap 1000 (di akhir file)
    if len(current_batch) > 0:
        yield torch.stack(current_batch)

if __name__ == "__main__":
    # Konfigurasi Pengujian
    FILE_TARGET = "data/raw/raw_queries.csv"
    BATCH_SIZE = 10_000 # Kita proses 10.000 kalimat sekaligus per rombongan
    
    print(f"🚀 Memulai Pipeline Tensor Transformation (Batch Size: {BATCH_SIZE:,})...")
    start_time = time.time()
    
    # Inisialisasi generator batch
    tensor_pipeline = generate_tensor_batches(FILE_TARGET, batch_size=BATCH_SIZE)
    
    batch_count = 0
    total_rows_processed = 0
    
    # Kita akan melakukan looping pada pipa batching
    for batch_tensor in tensor_pipeline:
        batch_count += 1
        total_rows_processed += len(batch_tensor)
        
        # Kita hanya mencetak informasi untuk 3 batch pertama agar terminal tidak penuh
        if batch_count <= 3:
            print(f"\n📦 Batch ke-{batch_count} Diterima!")
            print(f"   Bentuk (Shape) Tensor : {batch_tensor.shape} -> (Jumlah Baris, Panjang Karakter)")
            print(f"   Tipe Data Tensor      : {batch_tensor.dtype}")
            print(f"   Contoh Isi Baris 1    : {batch_tensor[0][:5]}... (5 angka pertama)")
            
    end_time = time.time()
    
    print("\n=== 📊 LAPORAN AKHIR TENSOR PIPELINE ===")
    print(f"Total Baris Diproses    : {total_rows_processed:,} baris")
    print(f"Total Batch Dihasilkan  : {batch_count:,} batch")
    print(f"Total Waktu Komputasi   : {end_time - start_time:.2f} detik")
    print("-" * 50)
    print("✅ Transformasi data tekstual ke matriks matematika berhasil tanpa OOM!")