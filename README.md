# 🖼️ LSM Image Restoration: Solusi Sistem Overdetermined

> **Penerapan Aljabar Linear & Informatika pada Pengolahan Citra Digital**

Repository ini berisi aplikasi web sederhana yang dibangun menggunakan **Python (Flask)** untuk mendemonstrasikan penyelesaian masalah **Sistem Persamaan Linear (SPL) Overdetermined** menggunakan **Least Squares Method (LSM)**.

---

## 📖 Deskripsi Proyek
Dalam dunia pengolahan citra (*Image Processing*), seringkali kita menemui gambar yang rusak akibat *noise* atau data piksel yang hilang. Secara matematis, memprediksi kembali nilai piksel yang benar dari data yang berantakan seringkali menghasilkan sistem persamaan yang **Overdetermined** (jumlah persamaan lebih banyak daripada jumlah variabel).

Aplikasi ini bertujuan untuk melakukan "Image Restoration" (perbaikan citra) dengan meminimalkan error prediksi nilai piksel menggunakan pendekatan kuadrat terkecil (Least Squares).

## 🧮 Konsep Matematika
Proyek ini menerapkan konsep:
1.  **Sistem Overdetermined:** Sistem persamaan $Ax = b$ di mana matriks $A$ memiliki lebih banyak baris daripada kolom (m > n). Sistem ini biasanya tidak memiliki solusi eksak.
2.  **Least Squares Method (LSM):** Mencari solusi pendekatan $\hat{x}$ yang meminimalkan "kuadrat error" ($\|Ax - b\|^2$).
3.  **Normal Equation:** Solusi diperoleh dengan menyelesaikan persamaan $A^T A \hat{x} = A^T b$.

## 🛠️ Teknologi yang Digunakan
* **Backend:** Python (Flask)
* **Perhitungan:** NumPy (Linear Algebra Library)
* **Frontend:** HTML, CSS, JavaScript
* **Version Control:** Git & GitHub
🚀 Cara Menjalankan (Localhost)
Jika Anda ingin mencoba aplikasi ini di komputer Anda:

Clone repository ini:


git clone [https://github.com/ninjaIT02/LSM-Image-Restoration.git](https://github.com/ninjaIT02/LSM-Image-Restoration.git)
Masuk ke folder:


cd LSM-Image-Restoration
Install library yang dibutuhkan (jika belum):


pip install flask numpy
Jalankan aplikasi:


python app.py
Buka browser dan akses alamat yang muncul (biasanya http://127.0.0.1:5000).

👥 Tim Pengembang (Kelompok 3)
Berikut adalah anggota tim yang berkontribusi dalam proyek ini:

Muhammad Fadhil Ferdinan (2401020047)

Septia Dwi Ananta (2401020074)

Sheren Naomi B (2401020077)

Nur Indah Sari (2401020080)

Dibuat untuk memenuhi tugas mata kuliah Aljabar Linear & Informatika.

## 📂 Struktur Folder
```text
├── static/          # File CSS dan JavaScript
├── templates/       # File HTML (UI Aplikasi)
├── app.py           # Main driver (Backend Flask)
└── README.md        # Dokumentasi Proyek
