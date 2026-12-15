from datetime import date

from MODELS.konstanta import FORMAT_TGL
from SERVICES.keamanan import hash_password, verifikasi_password

class Anggota:
    def __init__(self, id_anggota, nama, alamat, no_telepon,
                 username=None, password_hash=None, tanggal_daftar=None):
        self._id_anggota = id_anggota
        self._nama = nama
        self._alamat = alamat
        self._no_telepon = no_telepon
        self._username = username
        self._password_hash = password_hash
        self._tanggal_daftar = tanggal_daftar or date.today().strftime(FORMAT_TGL)

    @property
    def id_anggota(self):
        return self._id_anggota

    @property
    def nama(self):
        return self._nama

    @property
    def alamat(self):
        return self._alamat

    @property
    def no_telepon(self):
        return self._no_telepon

    @property
    def username(self):
        return self._username

    @property
    def tanggal_daftar(self):
        return self._tanggal_daftar

    def cek_password(self, password):
        if not self._password_hash:
            return False
        return verifikasi_password(password, self._password_hash)

    def set_password(self, password_baru):
        self._password_hash = hash_password(password_baru)

    def ubah_data(self, nama=None, alamat=None, no_telepon=None):
        if nama:
            self._nama = nama
        if alamat:
            self._alamat = alamat
        if no_telepon:
            self._no_telepon = no_telepon

    def tampilkan_info(self):
        return (f"{self._id_anggota:<7} {self._nama:<25} "
                f"{self._alamat:<25} {self._no_telepon:<15} "
                f"{self._username or '-'}")

    def to_dict(self):
        return {"id_anggota": self._id_anggota, "nama": self._nama,
                "alamat": self._alamat, "no_telepon": self._no_telepon,
                "username": self._username,
                "password_hash": self._password_hash,
                "tanggal_daftar": self._tanggal_daftar,
                "status": "aktif"}

    @classmethod
    def from_dict(cls, d):
        return cls(d["id_anggota"], d["nama"], d["alamat"], d["no_telepon"],
                   d.get("username"), d.get("password_hash"),
                   d.get("tanggal_daftar"))
