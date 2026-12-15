from datetime import timedelta

from MODELS.transaksi import Transaksi
from MODELS.konstanta import (MAKS_PINJAM, DURASI_HARI, FORMAT_TGL, parse_tanggal,
                              DENDA_TIDAK_ADA, DENDA_BELUM_LUNAS)


class Peminjaman(Transaksi):
    JENIS = "peminjaman"

    def __init__(self, id_transaksi, id_anggota, id_buku, tanggal_pinjam,
                 tanggal_jatuh_tempo=None, status="dipinjam",
                 tanggal_kembali=None, jumlah_hari_terlambat=0, denda=0,
                 status_denda=None, metode_bayar=None, tanggal_bayar=None,
                 nominal_bayar=None, tanggal_ajukan=None, no_receipt=None):
        super().__init__(id_transaksi, tanggal_pinjam)
        self._id_anggota = id_anggota
        self._id_buku = id_buku
        self._tanggal_jatuh_tempo = tanggal_jatuh_tempo or self.hitung_jatuh_tempo()
        self.status = status

        self.tanggal_kembali = tanggal_kembali
        self.jumlah_hari_terlambat = jumlah_hari_terlambat
        self.denda = denda
        if status_denda is None:
            status_denda = DENDA_BELUM_LUNAS if denda > 0 else DENDA_TIDAK_ADA
        self.status_denda = status_denda
        self.metode_bayar = metode_bayar
        self.tanggal_bayar = tanggal_bayar
        self.nominal_bayar = nominal_bayar
        self.tanggal_ajukan = tanggal_ajukan
        self.no_receipt = no_receipt

    @property
    def id_anggota(self):
        return self._id_anggota

    @property
    def id_buku(self):
        return self._id_buku

    @property
    def tanggal_pinjam(self):
        return self._tanggal_transaksi

    @property
    def tanggal_jatuh_tempo(self):
        return self._tanggal_jatuh_tempo

    def hitung_jatuh_tempo(self):
        return self._tanggal_transaksi + timedelta(days=DURASI_HARI)

    def ringkasan(self):
        return (f"{super().ringkasan()} anggota {self._id_anggota}, "
                f"buku {self._id_buku}, status {self.status}")

    def proses(self, perpustakaan):
        anggota = perpustakaan.cari_anggota_by_id(self._id_anggota)
        if anggota is None:
            raise ValueError("Anggota belum terdaftar.")
        buku = perpustakaan.cari_buku_by_id(self._id_buku)
        if buku is None:
            raise ValueError(f"Buku {self._id_buku} tidak ditemukan.")
        if perpustakaan.hitung_pinjaman_aktif(self._id_anggota) >= MAKS_PINJAM:
            raise ValueError(f"Batas peminjaman {MAKS_PINJAM} buku sudah tercapai.")
        if buku.stok <= 0:
            raise ValueError(f"Stok buku '{buku.judul}' habis.")
        buku.kurangi_stok()
        self.status = "dipinjam"

    def to_dict(self):
        return {
            "id_transaksi": self._id_transaksi,
            "jenis_transaksi": self.jenis,
            "id_anggota": self._id_anggota,
            "id_buku": self._id_buku,
            "tanggal_pinjam": self._tanggal_transaksi.strftime(FORMAT_TGL),
            "tanggal_jatuh_tempo": self._tanggal_jatuh_tempo.strftime(FORMAT_TGL),
            "status": self.status,
            "tanggal_kembali": (self.tanggal_kembali.strftime(FORMAT_TGL)
                                if self.tanggal_kembali else None),
            "jumlah_hari_terlambat": self.jumlah_hari_terlambat,
            "denda": self.denda,
            "status_denda": self.status_denda,
            "metode_bayar": self.metode_bayar,
            "tanggal_bayar": (self.tanggal_bayar.strftime(FORMAT_TGL)
                              if self.tanggal_bayar else None),
            "nominal_bayar": self.nominal_bayar,
            "tanggal_ajukan": self.tanggal_ajukan,
            "no_receipt": self.no_receipt,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            d["id_transaksi"], d["id_anggota"], d["id_buku"],
            parse_tanggal(d["tanggal_pinjam"]),
            parse_tanggal(d["tanggal_jatuh_tempo"]),
            d.get("status", "dipinjam"),
            parse_tanggal(d["tanggal_kembali"]) if d.get("tanggal_kembali") else None,
            d.get("jumlah_hari_terlambat", 0),
            d.get("denda", 0),
            d.get("status_denda"),
            d.get("metode_bayar"),
            parse_tanggal(d["tanggal_bayar"]) if d.get("tanggal_bayar") else None,
            d.get("nominal_bayar"),
            d.get("tanggal_ajukan"),
            d.get("no_receipt"),
        )