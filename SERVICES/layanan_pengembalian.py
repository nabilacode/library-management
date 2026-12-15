from datetime import date

from MODELS.pengembalian import Pengembalian
from MODELS.konstanta import DENDA_PER_HARI, FORMAT_TGL
from SERVICES.utilitas import format_rupiah, input_wajib, input_tanggal

class LayananPengembalian:
    def __init__(self, perpustakaan):
        self._lib = perpustakaan

    def kembalikan(self, id_transaksi, tanggal_kembali=None):
        tanggal_kembali = tanggal_kembali or date.today()
        pengembalian = Pengembalian(id_transaksi, tanggal_kembali)
        pengembalian.proses(self._lib)
        self._lib.simpan_transaksi()
        self._lib.simpan_buku()
        return pengembalian

def menu_pengembalian(lib):
    print("\n=== PENGEMBALIAN BUKU ===")
    id_a = input_wajib("ID anggota: ")
    if lib.cari_anggota_by_id(id_a) is None:
        print("  ! Anggota tidak ditemukan.")
        return
    aktif = lib.pinjaman_aktif_anggota(id_a)
    if not aktif:
        print("  Anggota ini tidak memiliki pinjaman aktif.")
        return
    print(f"{'ID Trx':<8} {'Buku':<8} {'Tgl Pinjam':<12} Jatuh Tempo")
    for t in aktif:
        print(f"{t.id_transaksi:<8} {t.id_buku:<8} "
              f"{t.tanggal_pinjam.strftime(FORMAT_TGL):<12} "
              f"{t.tanggal_jatuh_tempo.strftime(FORMAT_TGL)}")
    id_trx = input_wajib("ID transaksi yang dikembalikan: ")
    tgl = input_tanggal("Tanggal kembali (YYYY-MM-DD, Enter = hari ini): ")
    trx = lib.cari_transaksi_by_id(id_trx)
    if trx is None or trx.id_anggota.lower() != id_a.lower():
        print("  ! Transaksi tidak ditemukan untuk anggota ini.")
        return
    try:
        hasil = LayananPengembalian(lib).kembalikan(id_trx, tgl)
    except ValueError as e:
        print(f"  ! {e}")
        return
    print(f"  ✓ Buku dikembalikan. Terlambat: {hasil.jumlah_hari_terlambat} hari")
    if hasil.denda > 0:
        print(f"  Denda: {hasil.jumlah_hari_terlambat} hari x "
              f"{format_rupiah(DENDA_PER_HARI)} = {format_rupiah(hasil.denda)}")
    else:
        print("  Tidak ada denda.")
