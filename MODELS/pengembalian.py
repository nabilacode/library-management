from MODELS.transaksi import Transaksi
from MODELS.konstanta import (DENDA_PER_HARI, DENDA_TIDAK_ADA,
                              DENDA_BELUM_LUNAS, FORMAT_TGL)

class Pengembalian(Transaksi):
    JENIS = "pengembalian"

    def __init__(self, id_peminjaman, tanggal_kembali):
        super().__init__(f"R-{id_peminjaman}", tanggal_kembali)
        self._id_peminjaman = id_peminjaman
        self._tanggal_kembali = tanggal_kembali
        self.jumlah_hari_terlambat = 0
        self.denda = 0

    def hitung_denda(self, peminjaman):
        self.jumlah_hari_terlambat = max(
            0, (self._tanggal_kembali - peminjaman.tanggal_jatuh_tempo).days)
        self.denda = self.jumlah_hari_terlambat * DENDA_PER_HARI
        return self.denda

    def proses(self, perpustakaan):
        peminjaman = perpustakaan.cari_transaksi_by_id(self._id_peminjaman)
        if peminjaman is None:
            raise ValueError("Transaksi peminjaman tidak ditemukan.")
        if peminjaman.status != "dipinjam":
            raise ValueError("Transaksi ini sudah dikembalikan.")
        if self._tanggal_kembali < peminjaman.tanggal_pinjam:
            raise ValueError("Tanggal kembali tidak boleh sebelum tanggal pinjam.")

        self.hitung_denda(peminjaman)

        peminjaman.status = "dikembalikan"
        peminjaman.tanggal_kembali = self._tanggal_kembali
        peminjaman.jumlah_hari_terlambat = self.jumlah_hari_terlambat
        peminjaman.denda = self.denda
        peminjaman.status_denda = (DENDA_BELUM_LUNAS if self.denda > 0
                                   else DENDA_TIDAK_ADA)

        buku = perpustakaan.cari_buku_by_id(peminjaman.id_buku)
        if buku is not None:
            buku.tambah_stok()

    def to_dict(self):
        return {"id_transaksi": self._id_transaksi,
                "jenis_transaksi": self.jenis,
                "id_peminjaman": self._id_peminjaman,
                "tanggal_kembali": self._tanggal_kembali.strftime(FORMAT_TGL),
                "jumlah_hari_terlambat": self.jumlah_hari_terlambat,
                "denda": self.denda}