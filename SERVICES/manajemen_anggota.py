import re

from MODELS.anggota import Anggota
from MODELS.konstanta import MIN_PANJANG_PASSWORD
from SERVICES.utilitas import input_wajib, input_telepon, input_password


class ManajemenAnggota:
    def __init__(self, perpustakaan):
        self._lib = perpustakaan

    def validasi_username(self, username):
        if not re.fullmatch(r"[A-Za-z0-9_.]{4,20}", username):
            raise ValueError("Username 4-20 karakter: huruf, angka, titik, atau underscore.")
        if self._lib.cari_anggota_by_username(username) is not None:
            raise ValueError("Username sudah dipakai, pilih username lain.")

    def validasi_password(self, password):
        if len(password) < MIN_PANJANG_PASSWORD:
            raise ValueError(f"Password minimal {MIN_PANJANG_PASSWORD} karakter.")

    def tambah(self, nama, alamat, no_telepon, username, password):
        self.validasi_username(username)
        self.validasi_password(password)
        id_baru = self._lib.id_berikutnya(
            "A", [a.id_anggota for a in self._lib.daftar_anggota])
        anggota = Anggota(id_baru, nama, alamat, no_telepon, username)
        anggota.set_password(password)
        self._lib.daftar_anggota.append(anggota)
        self._lib.simpan_anggota()
        return anggota

    def cari(self, kata_kunci):
        k = kata_kunci.lower()
        return [a for a in self._lib.daftar_anggota
                if k in a.id_anggota.lower() or k in a.nama.lower()]

    def ubah(self, id_anggota, nama=None, alamat=None, no_telepon=None):
        anggota = self._lib.cari_anggota_by_id(id_anggota)
        if anggota is None:
            raise ValueError("Anggota tidak ditemukan.")
        anggota.ubah_data(nama, alamat, no_telepon)
        self._lib.simpan_anggota()

    def hapus(self, id_anggota):
        anggota = self._lib.cari_anggota_by_id(id_anggota)
        if anggota is None:
            raise ValueError("Anggota tidak ditemukan.")
        if self._lib.hitung_pinjaman_aktif(id_anggota) > 0:
            raise ValueError("Anggota masih memiliki buku yang belum dikembalikan.")
        if self._lib.total_denda_belum_lunas(id_anggota) > 0:
            raise ValueError("Anggota masih memiliki denda yang belum lunas.")
        self._lib.daftar_anggota.remove(anggota)
        self._lib.simpan_anggota()


def tampil_anggota(daftar):
    if not daftar:
        print("  (Tidak ada data anggota)")
        return
    print(f"{'ID':<7} {'Nama':<25} {'Alamat':<25} {'No. Telepon':<15} Username")
    print("-" * 85)
    for a in daftar:
        print(a.tampilkan_info())


def menu_anggota(lib):
    manajer = ManajemenAnggota(lib)
    while True:
        print("\n=== MANAJEMEN DATA ANGGOTA ===")
        print("1. Tambah anggota\n2. Lihat semua anggota\n3. Cari anggota")
        print("4. Ubah anggota\n5. Hapus anggota\n0. Kembali")
        pilih = input("Pilih: ").strip()
        try:
            if pilih == "1":
                nama = input_wajib("Nama       : ")
                alamat = input_wajib("Alamat     : ")
                telp = input_telepon("No. Telepon: ")
                username = input_wajib("Username   : ")
                manajer.validasi_username(username)
                password = input_password("Password   : ")
                manajer.validasi_password(password)
                a = manajer.tambah(nama, alamat, telp, username, password)
                print(f"  ✓ Anggota ditambahkan dengan ID {a.id_anggota}.")
            elif pilih == "2":
                tampil_anggota(lib.daftar_anggota)
            elif pilih == "3":
                tampil_anggota(manajer.cari(input_wajib("Kata kunci (ID/nama): ")))
            elif pilih == "4":
                id_a = input_wajib("ID anggota: ")
                a = lib.cari_anggota_by_id(id_a)
                if a is None:
                    print("  ! Anggota tidak ditemukan.")
                    continue
                print("  (Kosongkan input untuk mempertahankan data lama)")
                nama = input(f"Nama [{a.nama}]: ").strip()
                alamat = input("Alamat baru: ").strip()
                telp = input_telepon("No. telepon baru: ", boleh_kosong=True)
                manajer.ubah(id_a, nama, alamat, telp)
                print("  ✓ Data anggota diperbarui.")
            elif pilih == "5":
                id_a = input_wajib("ID anggota yang dihapus: ")
                a = lib.cari_anggota_by_id(id_a)
                if a is None:
                    print("  ! Anggota tidak ditemukan.")
                    continue
                if input(f"Hapus {a.nama}? (y/n): ").strip().lower() == "y":
                    manajer.hapus(id_a)
                    print("  ✓ Anggota dihapus.")
            elif pilih == "0":
                return
            else:
                print("  ! Pilihan tidak valid.")
        except ValueError as e:
            print(f"  ! {e}")
