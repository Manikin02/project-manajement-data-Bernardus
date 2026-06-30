"""
pemilih.py
Modul untuk mengelola data pemilih: tambah, lihat, dan validasi ID unik.

Struktur data pemilih:
{"id": "PM001", "nama": "Ayu", "jurusan": "SI", "sudah_memilih": False}
"""

from modul.utils import load_data, save_data, cetak_garis, input_tidak_kosong, jeda

FILE_PEMILIH = "data/pemilih.json"


def get_semua_pemilih():
    """Mengambil seluruh data pemilih dari file."""
    return load_data(FILE_PEMILIH)


def cari_pemilih(id_pemilih, daftar_pemilih=None):
    """Mencari satu pemilih berdasarkan ID. Mengembalikan dict atau None."""
    if daftar_pemilih is None:
        daftar_pemilih = get_semua_pemilih()
    for pemilih in daftar_pemilih:
        if pemilih["id"].upper() == id_pemilih.upper():
            return pemilih
    return None


def id_sudah_terpakai(id_pemilih, daftar_pemilih=None):
    """Mengecek apakah ID pemilih sudah ada (validasi keunikan)."""
    return cari_pemilih(id_pemilih, daftar_pemilih) is not None


def tambah_pemilih():
    """Alur CLI untuk menambah satu data pemilih baru dengan validasi ID unik."""
    cetak_garis()
    print("TAMBAH DATA PEMILIH")
    cetak_garis()

    daftar_pemilih = get_semua_pemilih()

    while True:
        id_pemilih = input_tidak_kosong("Masukkan ID Pemilih (contoh: PM001): ").upper()
        if id_sudah_terpakai(id_pemilih, daftar_pemilih):
            print(f"[!] ID '{id_pemilih}' sudah terdaftar. Gunakan ID lain.")
            continue
        break

    nama = input_tidak_kosong("Masukkan Nama Pemilih: ")
    jurusan = input_tidak_kosong("Masukkan Jurusan: ")

    pemilih_baru = {
        "id": id_pemilih,
        "nama": nama,
        "jurusan": jurusan,
        "sudah_memilih": False,
    }

    daftar_pemilih.append(pemilih_baru)

    if save_data(FILE_PEMILIH, daftar_pemilih):
        print(f"\n[OK] Pemilih '{nama}' ({id_pemilih}) berhasil ditambahkan.")
    else:
        print("\n[ERROR] Gagal menyimpan data pemilih.")

    jeda()


def tampilkan_daftar_pemilih():
    """Menampilkan seluruh data pemilih dalam bentuk tabel sederhana."""
    cetak_garis()
    print("DAFTAR PEMILIH")
    cetak_garis()

    daftar_pemilih = get_semua_pemilih()

    if not daftar_pemilih:
        print("Belum ada data pemilih.")
    else:
        print(f"{'ID':<8}{'Nama':<20}{'Jurusan':<10}{'Status':<15}")
        cetak_garis()
        for p in daftar_pemilih:
            status = "Sudah memilih" if p["sudah_memilih"] else "Belum memilih"
            print(f"{p['id']:<8}{p['nama']:<20}{p['jurusan']:<10}{status:<15}")

    jeda()


def update_status_memilih(id_pemilih):
    """Mengubah status 'sudah_memilih' menjadi True untuk pemilih tertentu, lalu menyimpan."""
    daftar_pemilih = get_semua_pemilih()
    pemilih = cari_pemilih(id_pemilih, daftar_pemilih)
    if pemilih is None:
        return False
    pemilih["sudah_memilih"] = True
    return save_data(FILE_PEMILIH, daftar_pemilih)
