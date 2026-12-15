
from SERVICES.autentikasi import Autentikasi
from SERVICES.perpustakaan import Perpustakaan
from SERVICES.manajemen_buku import menu_buku
from SERVICES.manajemen_anggota import menu_anggota, ManajemenAnggota
from SERVICES.layanan_peminjaman import menu_peminjaman
from SERVICES.layanan_pengembalian import menu_pengembalian
from SERVICES.riwayat_transaksi import menu_riwayat
from SERVICES.laporan_perpustakaan import menu_laporan
from SERVICES.layanan_denda import menu_denda
from SERVICES.autentikasi_anggota import AutentikasiAnggota
from SERVICES.katalog_buku import lihat_semua_buku, cari_buku
from SERVICES.area_anggota import menu_anggota_login, banner_notifikasi
from SERVICES.utilitas import input_wajib, input_telepon, input_password


# ==================================================
# MENU 1 - PILIHAN AKSES
# ==================================================

def menu_awal():
    lebar = 60

    print("\n")
    print("=" * lebar)
    print("LIBRARY MANAGEMENT SYSTEM".center(lebar))
    print("SISTEM INFORMASI MANAJEMEN PERPUSTAKAAN".center(lebar))
    print("=" * lebar)
    print("\n")
    print("MENU UTAMA".center(lebar))
    print("-" * lebar)
    print("1. Login")
    print("2. Tidak Login")
    print("0. Keluar Aplikasi")
    print("=" * lebar)

    return input("Masukkan pilihan: ").strip()


# ==================================================
# MENU 2 - PILIHAN JENIS LOGIN
# ==================================================

def menu_pilihan_login():
    lebar = 60

    print("\n")
    print("=" * lebar)
    print("PILIHAN LOGIN".center(lebar))
    print("=" * lebar)
    print("1. Login Anggota")
    print("2. Login Admin")
    print("0. Kembali ke Menu Awal")
    print("=" * lebar)

    return input("Masukkan pilihan: ").strip()


# ==================================================
# LOGIN ADMIN
# ==================================================

def proses_login_admin():
    autentikasi = Autentikasi()

    print("\n")
    print("=" * 60)
    print("LOGIN ADMIN".center(60))
    print("=" * 60)

    username = input("Username : ").strip()
    password = input_password("Password : ")

    try:
        berhasil = autentikasi.login(username, password)

        if berhasil:
            print("\n" + "=" * 60)
            print("LOGIN BERHASIL!".center(60))
            print("Selamat datang, Admin".center(60))
            print("=" * 60)
            return True

        print("\nUsername atau password salah.")
        return False

    except (FileNotFoundError, ValueError) as error:
        print(f"\nTerjadi kesalahan: {error}")
        return False


# ==================================================
# LOGIN ANGGOTA
# ==================================================

def proses_login_anggota(perpustakaan):
    print("\n")
    print("=" * 60)
    print("LOGIN ANGGOTA".center(60))
    print("=" * 60)

    username = input("Username : ").strip()
    password = input_password("Password : ")

    anggota = AutentikasiAnggota(perpustakaan).login(
        username, password
    )

    if anggota is None:
        print("\nLogin gagal. Username atau password salah.")

        daftar = input(
            "Belum memiliki akun? Daftar sekarang? (y/n): "
        ).strip().lower()

        if daftar == "y":
            return proses_registrasi(perpustakaan)

        return None

    print("\n" + "=" * 60)
    print("LOGIN BERHASIL!".center(60))
    print(f"Selamat datang, {anggota.nama}".center(60))
    print("=" * 60)

    return anggota


# ==================================================
# REGISTRASI ANGGOTA
# ==================================================

def proses_registrasi(perpustakaan):
    print("\n")
    print("=" * 60)
    print("REGISTRASI ANGGOTA BARU".center(60))
    print("=" * 60)

    manajer = ManajemenAnggota(perpustakaan)

    try:
        nama = input_wajib("Nama lengkap : ")
        alamat = input_wajib("Alamat       : ")
        telepon = input_telepon("No. Telepon  : ")

        username = input_wajib("Username     : ")
        manajer.validasi_username(username)

        password = input_password("Password     : ")
        manajer.validasi_password(password)

        konfirmasi = input_password("Ulangi password: ")

        if konfirmasi != password:
            print("\nKonfirmasi password tidak cocok.")
            return None

        anggota = AutentikasiAnggota(perpustakaan).registrasi(
            nama, alamat, telepon, username, password
        )

        print("\n" + "=" * 60)
        print("REGISTRASI BERHASIL!".center(60))
        print(f"ID Anggota: {anggota.id_anggota}".center(60))
        print("Akun Anda langsung aktif.".center(60))
        print("=" * 60)

        return anggota

    except ValueError as error:
        print(f"\nRegistrasi gagal: {error}")
        return None


# ==================================================
# MENU 3 - MODE PENGUNJUNG
# ==================================================

def menu_pengunjung(perpustakaan):
    lebar = 60

    while True:
        print("\n")
        print("=" * lebar)
        print("MODE PENGUNJUNG".center(lebar))
        print("=" * lebar)

        print("STATUS : PENGUNJUNG (BELUM LOGIN)")
        print("Akses  : Melihat dan mencari koleksi buku")
        print("-" * lebar)

        print("1. Lihat Daftar Buku")
        print("2. Cari Buku")
        print("0. Kembali ke Menu Awal")

        print("=" * lebar)

        pilihan = input("Masukkan pilihan: ").strip()

        if pilihan == "1":
            lihat_semua_buku(perpustakaan)

        elif pilihan == "2":
            cari_buku(perpustakaan)

        elif pilihan == "0":
            print("\nKembali ke menu awal.")
            return

        else:
            print("\nPilihan tidak valid.")


# ==================================================
# MENU 4 - SESI ANGGOTA
# ==================================================

def sesi_anggota(perpustakaan, anggota):
    banner_notifikasi(perpustakaan, anggota)

    # Menu anggota yang sudah tersedia di area_anggota.py
    menu_anggota_login(perpustakaan, anggota)

    print("\nAnda telah logout dari akun anggota.")


# ==================================================
# MENU 5 - MENU ADMIN
# ==================================================

def menu_admin(perpustakaan):
    lebar = 60

    while True:
        print("\n")
        print("=" * lebar)
        print("MENU ADMIN".center(lebar))
        print("=" * lebar)

        print("1. Manajemen Data Buku")
        print("2. Manajemen Data Anggota")
        print("3. Peminjaman Buku")
        print("4. Pengembalian Buku")
        print("5. Riwayat Transaksi")
        print("6. Laporan Perpustakaan")
        print("7. Pembayaran Denda")
        print("0. Logout")

        print("=" * lebar)

        pilihan = input("Masukkan pilihan: ").strip()

        if pilihan == "1":
            menu_buku(perpustakaan)

        elif pilihan == "2":
            menu_anggota(perpustakaan)

        elif pilihan == "3":
            menu_peminjaman(perpustakaan)

        elif pilihan == "4":
            menu_pengembalian(perpustakaan)

        elif pilihan == "5":
            menu_riwayat(perpustakaan)

        elif pilihan == "6":
            menu_laporan(perpustakaan)

        elif pilihan == "7":
            menu_denda(perpustakaan)

        elif pilihan == "0":
            print("\nAdmin berhasil logout.")
            return

        else:
            print("\nPilihan tidak valid. Silakan pilih 0-7.")


# ==================================================
# PROGRAM UTAMA
# ==================================================

def main():
    try:
        perpustakaan = Perpustakaan()

    except (FileNotFoundError, ValueError) as error:
        print(f"\nGagal menjalankan sistem: {error}")
        return

    while True:

        # MENU 1
        pilihan = menu_awal()

        if pilihan == "1":

            # MENU 2
            jenis_login = menu_pilihan_login()

            if jenis_login == "1":
                anggota = proses_login_anggota(perpustakaan)

                if anggota is not None:
                    sesi_anggota(perpustakaan, anggota)

            elif jenis_login == "2":
                if proses_login_admin():
                    menu_admin(perpustakaan)

            elif jenis_login == "0":
                continue

            else:
                print("\nPilihan login tidak valid.")

        elif pilihan == "2":

            # MENU 3
            menu_pengunjung(perpustakaan)

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan")
            print("Library Management System.")
            print("Program selesai.")
            break

        else:
            print("\nPilihan tidak valid. Silakan pilih 0-2.")


if __name__ == "__main__":
    main()
