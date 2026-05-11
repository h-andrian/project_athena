#!/bin/bash
# Tujuan: Script ini mengotomatiskan pembuatan struktur folder standar industri MLOps.
# Baris pertama (#!/bin/bash) memberitahu sistem bahwa ini adalah script yang harus dijalankan oleh program Bash.

echo "Memulai pembangunan arsitektur Project Athena..."

# 1. Folder 'src' (Source): Tempat semua kode Python utama kita akan hidup.
# Kita gunakan parameter -p agar perintah tidak error jika foldernya sudah ada.
mkdir -p src
# Membuat file kosong bernama '__init__.py'. 
# Tujuannya: Memberitahu Python bahwa folder 'src' ini adalah modul resmi yang kodenya bisa saling dipanggil.
touch src/__init__.py

# 2. Folder 'data': Tempat kita menaruh file CSV bergiga-giga nantinya.
# Kita pisah menjadi 'raw' (data asli/mentah) dan 'processed' (data yang sudah dibersihkan).
mkdir -p data/raw
mkdir -p data/processed

# 3. Folder 'logs': Tempat server Linux mencatat (nge-log) semua aktivitas secara otomatis.
# Jika nanti jam 2 pagi server kehabisan memori, kita bisa tahu penyebabnya dari teks di dalam folder ini.
mkdir -p logs

# 4. Folder 'tests': Tempat kita menulis kode untuk mengetes apakah kode utama kita (di folder src) berfungsi dengan benar.
mkdir -p tests
touch tests/__init__.py

echo "Pembangunan arsitektur selesai! Gunakan perintah 'ls' untuk melihat hasilnya."