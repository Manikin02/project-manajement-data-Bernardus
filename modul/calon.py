"""
calon.py
Modul untuk mengelola data calon ketua organisasi: tambah, lihat, dan validasi ID unik.

Struktur data calon:
{"id": "CL001", "nama": "Budi", "visi": "Visi Misi", "jumlah_suara": 0}
"""

from modul.utils import load_data, save_data, cetak_garis, input_tidak_kosong, jeda

FILE_CALON = "data/calon.json"


def get_semua_calon():
    """Mengambil seluruh data calon dari file."""
    return load_data(FILE_CALON)


def cari_calon(id_calon, daftar_calon=None):
    """Mencari satu calon berdasarkan ID. Mengembalikan dict atau None."""
    if daftar_calon is None:
        daftar_calon = get_semua_calon()
    for calon in daftar_calon:
        if calon["id"].upper() == id_calon.upper():
            return calon
    return None


def id_sudah_terpakai(id_calon, daftar_calon=None):
    """Mengecek apakah ID calon sudah ada (validasi keunikan)."""
    return cari_calon(id_calon, daftar_calon) is not None


def tambah_calon():
    """Alur CLI untuk menambah satu data calon ketua baru dengan validasi ID unik."""
    cetak_garis()
    print("TAMBAH DATA CALON KETUA")
    cetak_garis()

    daftar_calon = get_semua_calon()

    while True:
        id_calon = input_tidak_kosong("Masukkan ID Calon (contoh: CL001): ").upper()
        if id_sudah_terpakai(id_calon, daftar_calon):
            print(f"[!] ID '{id_calon}' sudah terdaftar. Gunakan ID lain.")
            continue
        break

    nama = input_tidak_kosong("Masukkan Nama Calon: ")
    visi = input_tidak_kosong("Masukkan Visi & Misi: ")

    calon_baru = {
        "id": id_calon,
        "nama": nama,
        "visi": visi,
        "jumlah_suara": 0,
    }

    daftar_calon.append(calon_baru)

    if save_data(FILE_CALON, daftar_calon):
        print(f"\n[OK] Calon '{nama}' ({id_calon}) berhasil ditambahkan.")
    else:
        print("\n[ERROR] Gagal menyimpan data calon.")

    jeda()


def tampilkan_daftar_calon():
    """Menampilkan seluruh data calon ketua beserta jumlah suara saat ini."""
    cetak_garis()
    print("DAFTAR CALON KETUA")
    cetak_garis()

    daftar_calon = get_semua_calon()

    if not daftar_calon:
        print("Belum ada data calon.")
    else:
        for c in daftar_calon:
            print(f"ID    : {c['id']}")
            print(f"Nama  : {c['nama']}")
            print(f"Visi  : {c['visi']}")
            print(f"Suara : {c['jumlah_suara']}")
            cetak_garis(40, "-")

    jeda()


def tambah_suara(id_calon):
    """Menambah jumlah_suara calon tertentu sebanyak 1, lalu menyimpan."""
    daftar_calon = get_semua_calon()
    calon = cari_calon(id_calon, daftar_calon)
    if calon is None:
        return False
    calon["jumlah_suara"] += 1
    return save_data(FILE_CALON, daftar_calon)
