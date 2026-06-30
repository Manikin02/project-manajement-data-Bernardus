"""
main.py
Entry point aplikasi Simulasi E-Voting Pemilihan Ketua Organisasi Mahasiswa.

Nama  : Bernardus
NIM   : 20250040143

Jalankan dari root folder 'e_voting' dengan perintah:
    python main.py
"""

from modul.utils import cetak_judul, jeda
from modul.pemilih import tambah_pemilih, tampilkan_daftar_pemilih
from modul.calon import tambah_calon, tampilkan_daftar_calon
from modul.voting import proses_voting
from modul.statistik import tampilkan_statistik, ekspor_laporan


def tampilkan_menu():
    """Mencetak menu utama aplikasi."""
    cetak_judul("SISTEM SIMULASI E-VOTING")
    print("        PEMILIHAN KETUA ORGANISASI MAHASISWA")
    print()
    print("1. Tambah Data Pemilih")
    print("2. Lihat Daftar Pemilih")
    print("3. Tambah Data Calon Ketua")
    print("4. Lihat Daftar Calon Ketua")
    print("5. Lakukan Voting")
    print("6. Lihat Hasil & Statistik Pemilu")
    print("7. Ekspor Laporan Hasil (.txt)")
    print("0. Keluar")
    print()


def main():
    """Loop utama aplikasi: menampilkan menu dan mengarahkan ke fungsi terkait."""
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-7): ").strip()

        if pilihan == "1":
            tambah_pemilih()
        elif pilihan == "2":
            tampilkan_daftar_pemilih()
        elif pilihan == "3":
            tambah_calon()
        elif pilihan == "4":
            tampilkan_daftar_calon()
        elif pilihan == "5":
            proses_voting()
        elif pilihan == "6":
            tampilkan_statistik()
        elif pilihan == "7":
            ekspor_laporan()
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Sistem E-Voting. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak valid. Silakan masukkan angka 0-7.")
            jeda()


if __name__ == "__main__":
    main()
