# 🧹 Dataset Cleaning & Statistik Report

## 📘 Deskripsi
Proyek ini berisi dua skrip Python untuk melakukan:
1. **Pembersihan data mentah (raw dataset)** — menangani nilai kosong, salah format, dan NIM tidak valid.  
2. **Perhitungan statistik dasar** dari dataset yang sudah dibersihkan (mean, median, min, max, count).

---

## 📂 Struktur File
```
📁 Project Folder
│
├── Clean_dataset.py         # Script untuk membersihkan dataset mentah
├── dictionary_dataset.py    # Script untuk menghitung statistik dataset
├── dataset7.csv             # Dataset mentah (input)
└── dataset7_fixed.csv       # Dataset hasil pembersihan (output otomatis)
```

---

## ⚙️ Persiapan Lingkungan
Pastikan Python sudah terinstal (versi 3.8 atau lebih baru).  
Lalu instal dependensi dengan perintah berikut:

```bash
pip install pandas numpy
```

---

## 🚀 Cara Menjalankan

### 1️⃣ Menjalankan Pembersihan Data
File: **Clean_dataset.py**

```bash
python Clean_dataset.py
```

📌 Fungsi:
- Membaca file `dataset7.csv`
- Membersihkan data (hapus duplikat, ubah nilai kosong, perbaiki NIM)
- Menyimpan hasil ke file baru bernama `dataset7_fixed.csv`
- Jika file sudah ada, nama otomatis dibuat seperti `dataset7_fixed1.csv`, `dataset7_fixed2.csv`, dst.

Setelah selesai, terminal akan menampilkan pesan:
```
Selesai. File disimpan sebagai dataset7_fixed.csv
```

---

### 2️⃣ Menjalankan Statistik Dataset
File: **dictionary_dataset.py**

```bash
python dictionary_dataset.py
```

📌 Fungsi:
- Membaca file hasil pembersihan (`dataset7_fixed.csv`)
- Menghitung statistik:
  - Mean (rata-rata)
  - Median
  - Nilai maksimum & minimum
  - Jumlah data (count)
- Menampilkan hasil di terminal seperti berikut:

```
--- TUGAS1 ---
mean  : 78.5
median: 80.0
min   : 50.0
max   : 100.0
count : 30
```

---

## 🧩 Fungsi Utama

| File | Fungsi | Penjelasan Singkat |
|------|---------|--------------------|
| **Clean_dataset.py** | `to_number()`, `fix_nim()`, `is_probably_nim()` | Membersihkan nilai dan format data. |
| | `clean_df.to_csv()` | Menyimpan hasil pembersihan ke file baru. |
| **dictionary_dataset.py** | `load_dataset_to_dict()` | Membaca CSV menjadi dictionary Python. |
| | `mean_from_dict()`, `median_from_dict()`, `max_from_dict()`, `min_from_dict()` | Menghitung statistik dasar. |
| | `stats_report()` | Menggabungkan seluruh hasil statistik. |

---

## 💡 Catatan
- Pastikan file `dataset7.csv` berada di direktori yang sama dengan file Python.  
- Output hasil pembersihan (`dataset7_fixed.csv`) digunakan otomatis oleh `dictionary_dataset.py`.  
- Jika ingin mengganti nama file input, ubah parameter `path` pada fungsi `load_dataset_to_dict()`.
