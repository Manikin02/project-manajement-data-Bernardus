"""
voting.py
Modul untuk menjalankan proses voting:
- Validasi ID pemilih (terdaftar & belum memilih)
- Validasi ID calon (terdaftar)
- Update jumlah suara calon dan status pemilih
"""

from modul.utils import cetak_garis, input_tidak_kosong, jeda
from modul.pemilih import cari_pemilih, update_status_memilih
from modul.calon import cari_calon, tambah_suara, get_semua_calon


def proses_voting():
    """Alur CLI lengkap untuk satu kali proses voting oleh seorang pemilih."""
    cetak_garis()
    print("PROSES VOTING")
    cetak_garis()

    daftar_calon = get_semua_calon()
    if not daftar_calon:
        print("[!] Belum ada calon yang terdaftar. Voting tidak dapat dilakukan.")
        jeda()
        return

    id_pemilih = input_tidak_kosong("Masukkan ID Pemilih Anda: ").upper()
    pemilih = cari_pemilih(id_pemilih)

    if pemilih is None:
        print(f"[!] ID Pemilih '{id_pemilih}' tidak ditemukan. Voting dibatalkan.")
        jeda()
        return

    if pemilih["sudah_memilih"]:
        print(f"[!] Pemilih '{pemilih['nama']}' sudah pernah memilih sebelumnya.")
        jeda()
        return

    print(f"\nSelamat datang, {pemilih['nama']} ({pemilih['jurusan']})")
    print("\nDaftar Calon Ketua:")
    cetak_garis(40, "-")
    for c in daftar_calon:
        print(f"{c['id']} - {c['nama']}")
    cetak_garis(40, "-")

    id_calon = input_tidak_kosong("Masukkan ID Calon pilihan Anda: ").upper()
    calon = cari_calon(id_calon, daftar_calon)

    if calon is None:
        print(f"[!] ID Calon '{id_calon}' tidak ditemukan. Voting dibatalkan.")
        jeda()
        return

    konfirmasi = input(f"Anda yakin memilih '{calon['nama']}'? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("[!] Voting dibatalkan oleh pemilih.")
        jeda()
        return

    suara_berhasil = tambah_suara(id_calon)
    status_berhasil = update_status_memilih(id_pemilih)

    if suara_berhasil and status_berhasil:
        print(f"\n[OK] Terima kasih, {pemilih['nama']}. Suara Anda untuk '{calon['nama']}' telah tercatat.")
    else:
        print("\n[ERROR] Terjadi kesalahan saat menyimpan suara. Silakan hubungi panitia.")

    jeda()
