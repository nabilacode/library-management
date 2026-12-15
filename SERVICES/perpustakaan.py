from MODELS.buku import Buku
from MODELS.anggota import Anggota
from MODELS.peminjaman import Peminjaman
from MODELS.konstanta import DENDA_BELUM_LUNAS, DENDA_MENUNGGU
from SERVICES.penyimpanan_json import PenyimpananJSON

class Perpustakaan:
    def __init__(self):
        self._file_buku = PenyimpananJSON("STORAGE/buku.json")
        self._file_anggota = PenyimpananJSON("STORAGE/anggota.json")
        self._file_transaksi = PenyimpananJSON("STORAGE/transaksi.json")

        self.daftar_buku = []
        self.daftar_anggota = []
        self.daftar_transaksi = []

        self.muat_data()

    def muat_data(self):
        data_buku = self._file_buku.baca()
        data_anggota = self._file_anggota.baca()
        data_transaksi = self._file_transaksi.baca()

        self.daftar_buku = [
            Buku.from_dict(data) for data in data_buku
        ]

        self.daftar_anggota = [
            Anggota.from_dict(data) for data in data_anggota
        ]

        self.daftar_transaksi = [
            Peminjaman.from_dict(data) for data in data_transaksi
        ]

    def simpan_buku(self):
        data = [buku.to_dict() for buku in self.daftar_buku]
        self._file_buku.simpan(data)

    def simpan_anggota(self):
        data = [anggota.to_dict() for anggota in self.daftar_anggota]
        self._file_anggota.simpan(data)

    def simpan_transaksi(self):
        data = [
            transaksi.to_dict()
            for transaksi in self.daftar_transaksi
        ]
        self._file_transaksi.simpan(data)

    def cari_buku_by_id(self, id_buku):
        for buku in self.daftar_buku:
            if buku.id_buku.lower() == id_buku.lower():
                return buku
        return None

    def cari_anggota_by_id(self, id_anggota):
        for anggota in self.daftar_anggota:
            if anggota.id_anggota.lower() == id_anggota.lower():
                return anggota
        return None

    def cari_anggota_by_username(self, username):
        for anggota in self.daftar_anggota:
            if anggota.username and anggota.username.lower() == username.lower():
                return anggota
        return None

    def cari_buku_kata_kunci(self, kata_kunci):
        k = kata_kunci.lower()
        return [
            b for b in self.daftar_buku
            if k in b.id_buku.lower() or k in b.judul.lower()
            or k in b.penulis.lower() or k in b.penerbit.lower()
        ]

    def transaksi_anggota(self, id_anggota):
        return [
            t for t in self.daftar_transaksi
            if t.id_anggota.lower() == id_anggota.lower()
        ]

    def denda_belum_lunas(self, id_anggota=None):
        return [
            t for t in self.daftar_transaksi
            if t.status_denda in (DENDA_BELUM_LUNAS, DENDA_MENUNGGU)
            and (id_anggota is None
                 or t.id_anggota.lower() == id_anggota.lower())
        ]

    def total_denda_belum_lunas(self, id_anggota=None):
        return sum(t.denda for t in self.denda_belum_lunas(id_anggota))

    def cari_transaksi_by_id(self, id_transaksi):
        for transaksi in self.daftar_transaksi:
            if transaksi.id_transaksi.lower() == id_transaksi.lower():
                return transaksi
        return None

    def hitung_pinjaman_aktif(self, id_anggota):
        return sum(
            1 for transaksi in self.daftar_transaksi
            if transaksi.id_anggota.lower() == id_anggota.lower()
            and transaksi.status == "dipinjam"
        )

    def pinjaman_aktif_anggota(self, id_anggota):
        return [
            transaksi for transaksi in self.daftar_transaksi
            if transaksi.id_anggota.lower() == id_anggota.lower()
            and transaksi.status == "dipinjam"
        ]

    def id_berikutnya(self, awalan, daftar_id):
        nomor_terbesar = 0

        for id_data in daftar_id:
            if id_data.startswith(awalan):
                try:
                    nomor = int(id_data[len(awalan):])
                    nomor_terbesar = max(nomor_terbesar, nomor)
                except ValueError:
                    continue

        return f"{awalan}{nomor_terbesar + 1:03d}"