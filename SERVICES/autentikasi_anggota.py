from SERVICES.manajemen_anggota import ManajemenAnggota

class AutentikasiAnggota:
    def __init__(self, perpustakaan):
        self._lib = perpustakaan

    def login(self, username, password):
        anggota = self._lib.cari_anggota_by_username(username)
        if anggota is not None and anggota.cek_password(password):
            return anggota
        return None

    def registrasi(self, nama, alamat, no_telepon, username, password):
        return ManajemenAnggota(self._lib).tambah(
            nama, alamat, no_telepon, username, password)
