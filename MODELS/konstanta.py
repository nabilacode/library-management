from datetime import datetime

MAKS_PINJAM = 5
DURASI_HARI = 14
DENDA_PER_HARI = 500
FORMAT_TGL = "%Y-%m-%d"

BATAS_PENGINGAT_HARI = 3

DENDA_TIDAK_ADA = "tidak_ada"
DENDA_BELUM_LUNAS = "belum_lunas"
DENDA_MENUNGGU = "menunggu_konfirmasi"
DENDA_LUNAS = "lunas"

METODE_BAYAR = {"1": "tunai", "2": "qris"}

MIN_PANJANG_PASSWORD = 6

KATEGORI_BUKU = ["Hukum", "Informatika", "Novel", "Sains",
                 "Ekonomi", "Sejarah", "Lainnya"]
KATEGORI_DEFAULT = "Lainnya"

def parse_tanggal(teks):
    return datetime.strptime(teks, FORMAT_TGL).date()