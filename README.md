# Sistem Pendukung Keputusan Promosi Jabatan

Proyek akhir praktikum mata kuliah Sistem Cerdas dan Pendukung Keputusan (SCPK) yang membangun aplikasi Sistem Pendukung Keputusan berbasis Python untuk mengevaluasi dan memeringkatkan kandidat promosi jabatan karyawan menggunakan metode **Fuzzy Inference System (FIS) Mamdani**.

## Pratinjau Aplikasi
![Gambaran Proyek SPK Promosi Jabatan](Gambaran-Projek.jpeg)

## Fitur & Struktur Modul Aplikasi
Aplikasi dibangun secara modular dengan pemisahan antara mesin perhitungan logika fuzzy dan antarmuka tiap halaman:
* **Mesin Inferensi Fuzzy (`fuzzy_mamdani.py`):** Implementasi algoritma Fuzzy Mamdani mencakup proses fuzzifikasi, pembentukan basis aturan (*rule base*), implikasi, agregasi, hingga defuzzifikasi.
* **Navigasi Utama (`app.py`):** Pengendali alur utama dan tata letak antarhalaman aplikasi.
* **Halaman Beranda (`halaman_beranda.py`):** Ringkasan tujuan sistem dan panduan singkat penggunaan aplikasi.
* **Eksplorasi Dataset (`halaman_dataset.py`):** Menampilkan dan mengelola data evaluasi karyawan yang bersumber dari `train.csv`.
* **Konfigurasi Fuzzy (`halaman_fuzzy.py`):** Visualisasi variabel input/output, himpunan fuzzy, fungsi keanggotaan (*membership function*), dan aturan inferensi.
* **Simulasi Proses Perhitungan (`halaman_proses.py`):** Menampilkan tahapan perhitungan nilai kelayakan karyawan secara bertahap dari input hingga skor akhir.
* **Hasil Pemeringkatan (`halaman_ranking.py`):** Menyajikan daftar peringkat kandidat karyawan yang paling direkomendasikan untuk mendapatkan promosi jabatan.
* **Profil Pengembang (`halaman_profil.py`):** Informasi mengenai pembuat dan identitas proyek.

## Teknologi yang Digunakan
* **Bahasa Pemrograman:** Python
* **Metode Kecerdasan Buatan:** Fuzzy Inference System (FIS) Mamdani
* **Dataset:** `train.csv` (Data evaluasi kinerja dan profil karyawan)

## Cara Menjalankan di Lokal
1. Clone repositori ini:
   ```bash
   git clone [https://github.com/kresna0506/SPK-Promosi-Jabatan-Fuzzy-Mamdani.git](https://github.com/kresna0506/SPK-Promosi-Jabatan-Fuzzy-Mamdani.git)
