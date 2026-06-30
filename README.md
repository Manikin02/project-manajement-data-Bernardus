# Sistem Simulasi E-Voting Pemilihan Ketua Organisasi Mahasiswa

**Nama  :** Bernardus
**NIM   :** 20250040143
**Mata Kuliah:** Pemrograman (Python)

## Deskripsi

Program simulasi pemilu elektronik (e-voting) sederhana untuk memilih ketua
organisasi mahasiswa. Program mencakup pencatatan data pemilih, data calon
ketua, proses voting dengan validasi, serta analisis statistik hasil pemilu.
Seluruh program dibangun dengan Python murni (tanpa library eksternal) dan
dipisah ke dalam beberapa modul agar terstruktur dan mudah dipelihara.

## Struktur Folder

```
e_voting/
├── main.py
├── README.md
├── data/
│   ├── pemilih.json
│   └── calon.json
└── modul/
    ├── __init__.py
    ├── pemilih.py
    ├── calon.py
    ├── voting.py
    ├── statistik.py
    └── utils.py
```

## Fitur

1. **Daftar Pemilih** — tambah & lihat data pemilih, validasi ID unik.
2. **Daftar Calon Ketua** — tambah & lihat data calon, validasi ID unik.
3. **Voting** — setiap pemilih hanya bisa memilih satu kali, dengan validasi
   ID pemilih dan ID calon sebelum suara dicatat.
4. **Hasil Sementara** — menampilkan seluruh calon beserta jumlah suara.
5. **Statistik Pemilu** — total pemilih, jumlah yang sudah memilih,
   persentase partisipasi, dan calon dengan suara terbanyak.
6. **Fitur Lanjutan (kreativitas):**
   - Grafik batang berbasis teks untuk visualisasi cepat perolehan suara.
   - Ekspor laporan hasil pemilu ke file `laporan_hasil.txt`.

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Buka terminal, masuk ke folder `e_voting`.
3. Jalankan:

   ```bash
   python main.py
   ```

4. Ikuti menu yang muncul di layar (pilih angka 0–7).

## Alur Penggunaan yang Disarankan

1. Tambahkan beberapa data pemilih (menu 1).
2. Tambahkan beberapa data calon ketua (menu 3).
3. Lakukan voting untuk tiap pemilih (menu 5).
4. Lihat hasil dan statistik pemilu (menu 6).
5. Ekspor laporan hasil ke file teks jika diperlukan (menu 7).

## Penyimpanan Data

Data pemilih dan calon disimpan secara permanen dalam format JSON di dalam
folder `data/`, sehingga data tetap tersimpan walau program ditutup dan
dijalankan kembali.

## Version Control

Proyek ini menggunakan Git untuk version control. Riwayat commit mencakup
tahapan pengembangan dari struktur dasar, modul pemilih & calon, proses
voting, hingga modul statistik dan dokumentasi.
