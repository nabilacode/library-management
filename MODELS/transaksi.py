from abc import ABC, abstractmethod

class Transaksi(ABC):
    JENIS = "transaksi"

    def __init__(self, id_transaksi, tanggal_transaksi):
        if not id_transaksi:
            raise ValueError("ID transaksi tidak boleh kosong.")
        self._id_transaksi = id_transaksi
        self._tanggal_transaksi = tanggal_transaksi

    @property
    def id_transaksi(self):
        return self._id_transaksi

    @property
    def tanggal_transaksi(self):
        return self._tanggal_transaksi

    @property
    def jenis(self):
        return self.JENIS

    @abstractmethod
    def proses(self, perpustakaan):
        pass

    @abstractmethod
    def to_dict(self):
        pass

    def ringkasan(self):
        return (f"[{self.jenis.upper()}] {self._id_transaksi} "
                f"({self._tanggal_transaksi:%Y-%m-%d})")

    def __str__(self):
        return self.ringkasan()

    def __repr__(self):
        return f"{type(self).__name__}(id={self._id_transaksi!r})"

    def __eq__(self, lain):
        return (isinstance(lain, Transaksi)
                and self._id_transaksi.lower() == lain._id_transaksi.lower())

    def __hash__(self):
        return hash(self._id_transaksi.lower())