import csv
import time
import torch
from typing import Iterator, Dict, Any, List

# =====================================================================
# 1. CLASS DATA LOADER (Prinsip SRP: Hanya Mengurus Input/Output Data)
# =====================================================================
class CSVDataLoader:
    """Modul khusus untuk membaca data tabular berskala besar secara efisien."""
    
    def __init__(self, file_path: str):
        self.file_path = file_path

    def stream_data(self) -> Iterator[Dict[str, Any]]:
        """Membaca CSV menggunakan generator (O(1) Space Complexity)."""
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    yield row
        except FileNotFoundError:
            raise FileNotFoundError(f"💥 BENCANA: File {self.file_path} tidak ditemukan!")

# =====================================================================
# 2. CLASS TENSOR TRANSFORMER (Prinsip SRP: Hanya Mengurus Transformasi)
# =====================================================================
class TensorTransformer:
    """Modul khusus untuk mengubah teks murni menjadi representasi matematis."""
    
    def __init__(self, max_length: int = 32):
        self.max_length = max_length

    def encode_text(self, text: str) -> torch.Tensor:
        """Konversi string ke 1D PyTorch Tensor (ASCII + Padding)."""
        numeric_values = [ord(char) for char in text[:self.max_length]]
        padding_length = self.max_length - len(numeric_values)
        numeric_values.extend([0] * padding_length)
        
        return torch.tensor(numeric_values, dtype=torch.float32)

# =====================================================================
# 3. CLASS ORCHESTRATOR (Prinsip Dependency Injection)
# =====================================================================
class AthenaPipeline:
    """
    Mandor Pipeline. Class ini tidak peduli BAGAIMANA data dibaca atau 
    BAGAIMANA tensor dihitung. Ia hanya menghubungkan komponen yang disuntikkan.
    """
    
    # Kita "menyuntikkan" (inject) objek loader dan transformer ke dalam pipeline
    def __init__(self, data_loader: CSVDataLoader, transformer: TensorTransformer, batch_size: int = 1000):
        self.data_loader = data_loader
        self.transformer = transformer
        self.batch_size = batch_size

    def generate_batches(self) -> Iterator[torch.Tensor]:
        """Mengambil stream dari loader, diubah oleh transformer, lalu di-batch."""
        current_batch: List[torch.Tensor] = []
        
        # Panggil fungsi dari objek yang disuntikkan
        for row in self.data_loader.stream_data():
            raw_text = row["raw_query"]
            
            # Panggil fungsi dari objek transformer
            tensor_1d = self.transformer.encode_text(raw_text)
            current_batch.append(tensor_1d)
            
            if len(current_batch) == self.batch_size:
                yield torch.stack(current_batch)
                current_batch.clear() # Cegah OOM
                
        # Sisa data
        if current_batch:
            yield torch.stack(current_batch)

# =====================================================================
# BLOK EKSEKUSI UTAMA
# =====================================================================
if __name__ == "__main__":
    FILE_TARGET = "data/raw/raw_queries.csv"
    BATCH_SIZE = 50_000 # Kita set lebih besar: 50.000 baris per batch!
    
    print("🚀 Memulai Pipeline OOP Berstandar Enterprise...")
    start_time = time.time()
    
    # 1. Inisialisasi Objek (Instances) Independen
    loader_obj = CSVDataLoader(file_path=FILE_TARGET)
    transformer_obj = TensorTransformer(max_length=64) # Kita bisa ubah config dengan mudah
    
    # 2. Dependency Injection (Suntikkan objek ke dalam Pipeline)
    pipeline = AthenaPipeline(
        data_loader=loader_obj, 
        transformer=transformer_obj, 
        batch_size=BATCH_SIZE
    )
    
    # 3. Eksekusi Pipeline
    batch_count = 0
    total_rows = 0
    
    for batch_tensor in pipeline.generate_batches():
        batch_count += 1
        total_rows += len(batch_tensor)
        
        if batch_count <= 2: # Cetak 2 batch pertama saja
            print(f"   📦 [OOP] Batch {batch_count} | Shape: {batch_tensor.shape}")
            
    end_time = time.time()
    
    print("\n=== 📊 LAPORAN AKHIR PIPELINE OOP ===")
    print(f"Total Baris Diproses : {total_rows:,} baris")
    print(f"Total Batch (Tensor) : {batch_count:,} batch")
    print(f"Waktu Eksekusi       : {end_time - start_time:.2f} detik")
    print("-" * 50)
    print("✅ Refactoring SRP & Dependency Injection Selesai!")