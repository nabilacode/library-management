class RiwayatTransaksi:

    def __init__(self, daftar_transaksi):
        self.daftar_transaksi = daftar_transaksi

    def tampilkan_riwayat(self):
        print("\n" + "=" * 60)
        print("                  RIWAYAT TRANSAKSI")
        print("=" * 60)

        if not self.daftar_transaksi:
            print("Belum ada riwayat transaksi.")
            return

        for transaksi in self.daftar_transaksi:
            print("-" * 60)
            print(f"ID Transaksi    : {transaksi.id_transaksi}")
            print(f"ID Anggota      : {transaksi.id_anggota}")
            print(f"ID Buku         : {transaksi.id_buku}")
            print(f"Tanggal Pinjam  : {transaksi.tanggal_pinjam}")
            print(f"Jatuh Tempo     : {transaksi.tanggal_jatuh_tempo}")
            print(f"Tanggal Kembali : {transaksi.tanggal_kembali or '-'}")
            print(f"Status          : {transaksi.status}")
            print(f"Denda           : Rp{transaksi.denda:,}")
            print(f"Status Denda    : {transaksi.status_denda}")

        print("=" * 60)

    def tampilkan_peminjaman_aktif(self):
        print("\n" + "=" * 60)
        print("                   PEMINJAMAN AKTIF")
        print("=" * 60)

        ditemukan = False

        for transaksi in self.daftar_transaksi:
            if transaksi.status == "dipinjam":
                ditemukan = True
                print("-" * 60)
                print(f"ID Transaksi : {transaksi.id_transaksi}")
                print(f"ID Anggota   : {transaksi.id_anggota}")
                print(f"ID Buku      : {transaksi.id_buku}")
                print(f"Jatuh Tempo  : {transaksi.tanggal_jatuh_tempo}")

        if not ditemukan:
            print("Tidak ada peminjaman aktif.")

        print("=" * 60)

    def tampilkan_pengembalian(self):
        print("\n" + "=" * 60)
        print("                 RIWAYAT PENGEMBALIAN")
        print("=" * 60)

        ditemukan = False

        for transaksi in self.daftar_transaksi:
            if transaksi.status == "dikembalikan":
                ditemukan = True
                print("-" * 60)
                print(f"ID Transaksi    : {transaksi.id_transaksi}")
                print(f"ID Anggota      : {transaksi.id_anggota}")
                print(f"ID Buku         : {transaksi.id_buku}")
                print(f"Tanggal Kembali : {transaksi.tanggal_kembali or '-'}")
                print(f"Denda           : Rp{transaksi.denda:,}")

        if not ditemukan:
            print("Belum ada buku yang dikembalikan.")

        print("=" * 60)


def menu_riwayat(perpustakaan):
    riwayat = RiwayatTransaksi(perpustakaan.daftar_transaksi)

    while True:
        print("\n========== RIWAYAT TRANSAKSI ==========")
        print("1. Tampilkan Semua Riwayat")
        print("2. Tampilkan Peminjaman Aktif")
        print("3. Tampilkan Riwayat Pengembalian")
        print("4. Kembali ke Menu Utama")
        print("=======================================")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            riwayat.tampilkan_riwayat()
        elif pilihan == "2":
            riwayat.tampilkan_peminjaman_aktif()
        elif pilihan == "3":
            riwayat.tampilkan_pengembalian()
        elif pilihan == "4":
            break
        else:
            print("Pilihan tidak valid.")
