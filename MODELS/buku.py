from MODELS.konstanta import KATEGORI_BUKU, KATEGORI_DEFAULT

class Buku:
    def __init__(self, id_buku, judul, penulis, penerbit,
                 tahun_terbit, stok, kategori=KATEGORI_DEFAULT):
        self._id_buku = id_buku
        self._judul = judul
        self._penulis = penulis
        self._penerbit = penerbit
        self._tahun_terbit = tahun_terbit
        self._stok = stok
        self._kategori = kategori

    @property
    def id_buku(self):
        return self._id_buku

    @property
    def judul(self):
        return self._judul

    @property
    def penulis(self):
        return self._penulis

    @property
    def penerbit(self):
        return self._penerbit

    @property
    def tahun_terbit(self):
        return self._tahun_terbit

    @property
    def stok(self):
        return self._stok

    @property
    def kategori(self):
        return self._kategori

    def ubah_data(self, judul=None, penulis=None, penerbit=None,
                  tahun_terbit=None, stok=None, kategori=None):
        if judul is not None and judul.strip():
            self._judul = judul
        if penulis is not None and penulis.strip():
            self._penulis = penulis
        if penerbit is not None and penerbit.strip():
            self._penerbit = penerbit
        if tahun_terbit is not None:
            self._tahun_terbit = tahun_terbit
        if stok is not None:
            if stok < 0:
                raise ValueError("Stok tidak boleh negatif.")
            self._stok = stok
        if kategori is not None:
            if kategori not in KATEGORI_BUKU:
                raise ValueError("Kategori tidak valid.")
            self._kategori = kategori

    def kurangi_stok(self):
        if self._stok <= 0:
            raise ValueError("Stok buku habis.")
        self._stok -= 1

    def tambah_stok(self):
        self._stok += 1

    def tampilkan_info(self):
        return (
            f"{self._id_buku:<8}"
            f"{self._judul:<30}"
            f"{self._penulis:<25}"
            f"{self._penerbit:<30}"
            f"{self._tahun_terbit:<10}"
            f"{self._kategori:<13}"
            f"{self._stok:>5}"
        )

    def to_dict(self):
        return {
            "id_buku": self._id_buku,
            "judul": self._judul,
            "penulis": self._penulis,
            "penerbit": self._penerbit,
            "tahun_terbit": self._tahun_terbit,
            "stok": self._stok,
            "kategori": self._kategori
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id_buku"],
            data["judul"],
            data["penulis"],
            data["penerbit"],
            data["tahun_terbit"],
            data["stok"],
            data.get("kategori", KATEGORI_DEFAULT)
        )