from datetime import date
from getpass import getpass

from MODELS.konstanta import parse_tanggal
from MODELS.konstanta import KATEGORI_BUKU

def pilih_kategori(boleh_kosong=False):
    print("Kategori:")
    for i, k in enumerate(KATEGORI_BUKU, 1):
        print(f"  {i}. {k}")
    while True:
        nilai = input("Pilih nomor kategori: ").strip()
        if not nilai and boleh_kosong:
            return None
        if nilai.isdigit() and 1 <= int(nilai) <= len(KATEGORI_BUKU):
            return KATEGORI_BUKU[int(nilai) - 1]
        print("  ! Pilihan tidak valid.")

def format_rupiah(nominal):
    return "Rp{:,}".format(nominal).replace(",", ".")

def input_wajib(label):
    while True:
        nilai = input(label).strip()
        if nilai:
            return nilai
        print("  ! Input tidak boleh kosong.")

def input_telepon(label, boleh_kosong=False):
    while True:
        nilai = input(label).strip()
        if not nilai and boleh_kosong:
            return ""
        if nilai.isdigit() and 8 <= len(nilai) <= 15:
            return nilai
        print("  ! Nomor telepon harus berupa angka (8-15 digit).")

def input_tanggal(label):
    while True:
        nilai = input(label).strip()
        if not nilai:
            return date.today()
        try:
            return parse_tanggal(nilai)
        except ValueError:
            print("  ! Format tanggal harus YYYY-MM-DD (contoh 2026-11-27).")


def input_password(label):
    try:
        return getpass(label).strip()
    except (EOFError, KeyboardInterrupt):
        raise
    except Exception:
        return input(label).strip()
