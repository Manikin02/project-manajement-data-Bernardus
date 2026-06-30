"""
statistik.py
Modul untuk analisis statistik hasil pemilu:
- Total pemilih
- Jumlah yang sudah memilih
- Persentase partisipasi
- Calon dengan suara terbanyak

Fitur lanjutan (kreativitas):
- Grafik batang sederhana berbasis teks (text-based bar chart) untuk visualisasi suara
- Ekspor hasil pemilu ke file teks (laporan_hasil.txt)
"""

from modul.utils import cetak_garis, jeda
from modul.pemilih import get_semua_pemilih
from modul.calon import get_semua_calon


def hitung_statistik():
    """Menghitung dan mengembalikan ringkasan statistik pemilu sebagai dict."""
    daftar_pemilih = get_semua_pemilih()
    daftar_calon = get_semua_calon()

    total_pemilih = len(daftar_pemilih)
    sudah_memilih = sum(1 for p in daftar_pemilih if p["sudah_memilih"])
    persentase = (sudah_memilih / total_pemilih * 100) if total_pemilih > 0 else 0.0

    calon_terbanyak = None
    if daftar_calon:
        calon_terbanyak = max(daftar_calon, key=lambda c: c["jumlah_suara"])

    return {
        "total_pemilih": total_pemilih,
        "sudah_memilih": sudah_memilih,
        "belum_memilih": total_pemilih - sudah_memilih,
        "persentase_partisipasi": round(persentase, 2),
        "calon_terbanyak": calon_terbanyak,
        "daftar_calon": daftar_calon,
    }


def cetak_grafik_batang(daftar_calon, lebar_maks=40):
    """Mencetak grafik batang sederhana berbasis teks untuk jumlah suara tiap calon."""
    if not daftar_calon:
        print("Belum ada data calon untuk ditampilkan grafiknya.")
        return

    suara_maks = max((c["jumlah_suara"] for c in daftar_calon), default=0)
    suara_maks = suara_maks if suara_maks > 0 else 1

    for c in daftar_calon:
        panjang_batang = int((c["jumlah_suara"] / suara_maks) * lebar_maks)
        batang = "#" * panjang_batang
        print(f"{c['nama']:<15} | {batang} {c['jumlah_suara']}")


def tampilkan_statistik():
    """Menampilkan ringkasan statistik pemilu beserta grafik batang ke layar."""
    cetak_garis()
    print("STATISTIK PEMILU")
    cetak_garis()

    stat = hitung_statistik()

    print(f"Total Pemilih          : {stat['total_pemilih']}")
    print(f"Sudah Memilih          : {stat['sudah_memilih']}")
    print(f"Belum Memilih          : {stat['belum_memilih']}")
    print(f"Persentase Partisipasi : {stat['persentase_partisipasi']}%")

    if stat["calon_terbanyak"] is not None and stat["calon_terbanyak"]["jumlah_suara"] > 0:
        ct = stat["calon_terbanyak"]
        print(f"Calon Suara Terbanyak  : {ct['nama']} ({ct['jumlah_suara']} suara)")
    else:
        print("Calon Suara Terbanyak  : Belum ada suara masuk")

    print()
    print("Grafik Perolehan Suara:")
    cetak_garis(40, "-")
    cetak_grafik_batang(stat["daftar_calon"])

    jeda()


def ekspor_laporan(filepath="laporan_hasil.txt"):
    """Fitur lanjutan: mengekspor ringkasan hasil pemilu ke file teks."""
    cetak_garis()
    print("EKSPOR LAPORAN HASIL PEMILU")
    cetak_garis()

    stat = hitung_statistik()

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("LAPORAN HASIL PEMILU KETUA ORGANISASI MAHASISWA\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Total Pemilih          : {stat['total_pemilih']}\n")
            f.write(f"Sudah Memilih          : {stat['sudah_memilih']}\n")
            f.write(f"Belum Memilih          : {stat['belum_memilih']}\n")
            f.write(f"Persentase Partisipasi : {stat['persentase_partisipasi']}%\n\n")

            f.write("Rincian Perolehan Suara per Calon:\n")
            f.write("-" * 50 + "\n")
            for c in stat["daftar_calon"]:
                f.write(f"{c['id']} - {c['nama']:<20} : {c['jumlah_suara']} suara\n")

            f.write("\n")
            if stat["calon_terbanyak"] is not None and stat["calon_terbanyak"]["jumlah_suara"] > 0:
                ct = stat["calon_terbanyak"]
                f.write(f"Pemenang Sementara: {ct['nama']} dengan {ct['jumlah_suara']} suara\n")
            else:
                f.write("Pemenang Sementara: Belum ada suara masuk\n")

        print(f"[OK] Laporan berhasil diekspor ke '{filepath}'.")
    except IOError as e:
        print(f"[ERROR] Gagal mengekspor laporan: {e}")

    jeda()
