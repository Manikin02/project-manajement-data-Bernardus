"""
utils.py
Modul utilitas umum: load/save data JSON, fungsi tampilan, dan validasi input.
"""

import json
import os


def load_data(filepath):
    """Membaca data dari file JSON. Jika file tidak ada/kosong, kembalikan list kosong."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, IOError) as e:
        print(f"[ERROR] Gagal membaca file {filepath}: {e}")
        return []


def save_data(filepath, data):
    """Menyimpan data (list/dict) ke file JSON dengan format rapi."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"[ERROR] Gagal menyimpan file {filepath}: {e}")
        return False


def cetak_garis(panjang=60, karakter="="):
    """Mencetak garis pemisah untuk mempercantik tampilan CLI."""
    print(karakter * panjang)


def cetak_judul(judul):
    """Mencetak judul dengan format header yang konsisten."""
    cetak_garis()
    print(judul.center(60))
    cetak_garis()


def input_tidak_kosong(prompt):
    """Meminta input dari user dan memastikan tidak kosong."""
    while True:
        nilai = input(prompt).strip()
        if nilai:
            return nilai
        print("[!] Input tidak boleh kosong. Silakan coba lagi.")


def input_pilihan_menu(prompt, pilihan_valid):
    """Meminta input menu dan memvalidasi apakah ada dalam daftar pilihan valid."""
    while True:
        pilihan = input(prompt).strip()
        if pilihan in pilihan_valid:
            return pilihan
        print(f"[!] Pilihan tidak valid. Pilih salah satu dari: {', '.join(pilihan_valid)}")


def jeda():
    """Memberi jeda agar user dapat membaca output sebelum layar berikutnya."""
    input("\nTekan ENTER untuk melanjutkan...")
