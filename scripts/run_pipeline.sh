#!/bin/bash
# =====================================================================
# SCRIPT: run_pipeline.sh
# TUJUAN: Menjalankan Python Pipeline secara Headless dan merekam metrik OS
# =====================================================================

# 1. Mendefinisikan Variabel (Jalur file dan penamaan log)
CSV_FILE="data/raw/raw_queries.csv"
LOG_DIR="logs"

# Membuat nama file log yang unik berdasarkan waktu (Timestamp)
# Contoh: pipeline_20260511_224500.log
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
EXEC_LOG="${LOG_DIR}/pipeline_${TIMESTAMP}.log"
TELEMETRY_LOG="${LOG_DIR}/telemetry_${TIMESTAMP}.log"

echo "======================================================"
echo "🚀 INISIALISASI PROJECT ATHENA (PRODUCTION BASH MODE)"
echo "======================================================"

# 2. Verifikasi dan Aktivasi Virtual Environment
# Jika folder .venv ada, aktifkan. Jika tidak, hentikan program.
if [ -d ".venv" ]; then
    echo "✅ [1/3] Mengaktifkan Virtual Environment..."
    source .venv/bin/activate
else
    echo "❌ BENCANA: Virtual Environment (.venv) tidak ditemukan!"
    exit 1
fi

# 3. Eksekusi Python secara Headless (Background)
echo "✅ [2/3] Menjalankan Pipeline Python di Background..."
echo "📁 Target CSV: $CSV_FILE"
echo "📝 Log Eksekusi: $EXEC_LOG"

# PENJELASAN SINTAKS SAKTI INI:
# > "$EXEC_LOG" : Membuang semua tulisan 'print' dari Python ke dalam file teks.
# 2>&1          : Membuang semua tulisan Error (stderr) ke tempat yang sama.
# &             : Menjalankan program di background (melepasnya dari terminal ini).
python src/project_athena/main.py --input "$CSV_FILE" --batch-size 100000 --max-len 64 > "$EXEC_LOG" 2>&1 &

# Mengambil Process ID (PID) dari perintah terakhir yang dijalankan (program Python kita)
PYTHON_PID=$!
echo "⚙️ Pipeline berjalan dengan Process ID (PID): $PYTHON_PID"

# 4. Loop Telemetri OS (Memantau RAM)
echo "✅ [3/3] Memulai Telemetri Memori RAM (Log: $TELEMETRY_LOG)..."
echo "Anda sekarang bisa mengetik perintah lain di terminal ini."
echo "======================================================"

# Menulis header ke file telemetri
echo "TIMESTAMP | PID | RAM_USAGE_MB" > "$TELEMETRY_LOG"

# Loop ini akan terus berjalan SELAMA program Python (PYTHON_PID) masih hidup
# ps -p = mengecek apakah PID tersebut masih ada di Task Manager Linux
while ps -p $PYTHON_PID > /dev/null
do
    # Mengambil penggunaan RAM (Resident Set Size) dari program Python
    # Menggunakan AWK (Fortune 500 Stack) untuk membagi ukuran Kilobyte dengan 1024 agar jadi Megabyte
    RAM_USAGE=$(ps -p $PYTHON_PID -o rss= | awk '{printf "%.2f", $1/1024}')
    
    # Mencatat waktu saat ini
    CURRENT_TIME=$(date +"%H:%M:%S")
    
    # Menulis ke file telemetri
    echo "$CURRENT_TIME | $PYTHON_PID | $RAM_USAGE MB" >> "$TELEMETRY_LOG"
    
    # Jeda 1 detik agar tidak membebani CPU
    sleep 1
done

echo "🎉 PROSES SELESAI! (Program Python PID $PYTHON_PID telah berhenti)."
echo "Silakan cek file log di dalam folder 'logs'."