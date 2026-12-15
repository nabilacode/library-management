class LaporanPerpustakaan:

    def __init__(self, daftar_buku, daftar_anggota, daftar_transaksi):
        self.daftar_buku = daftar_buku
        self.daftar_anggota = daftar_anggota
        self.daftar_transaksi = daftar_transaksi

    def tampilkan_laporan(self):

        total_buku = len(self.daftar_buku)

        total_stok = sum(
            buku.stok for buku in self.daftar_buku
        )

        total_anggota = len(self.daftar_anggota)

        total_transaksi = len(self.daftar_transaksi)

        peminjaman_aktif = sum(
            1 for transaksi in self.daftar_transaksi
            if transaksi.status == "dipinjam"
        )

        total_pengembalian = sum(
            1 for transaksi in self.daftar_transaksi
            if transaksi.status == "dikembalikan"
        )

        total_denda = sum(
            transaksi.denda for transaksi in self.daftar_transaksi
        )

        denda_lunas = sum(
            t.denda for t in self.daftar_transaksi
            if t.status_denda == "lunas"
        )
        denda_belum_lunas = sum(
            t.denda for t in self.daftar_transaksi
            if t.status_denda in ("belum_lunas", "menunggu_konfirmasi")
        )

        # Menampilkan laporan
        print("\n")
        print("=" * 60)
        print("                  LAPORAN PERPUSTAKAAN")
        print("=" * 60)

        print("\nDATA KOLEKSI PERPUSTAKAAN")
        print("-" * 60)
        print(f"Jumlah Koleksi Buku  : {total_buku}")
        print(f"Total Stok Buku      : {total_stok}")
        print(f"Jumlah Anggota       : {total_anggota}")

        print("\nDATA TRANSAKSI")
        print("-" * 60)
        print(f"Total Transaksi      : {total_transaksi}")
        print(f"Peminjaman Aktif     : {peminjaman_aktif}")
        print(f"Total Pengembalian   : {total_pengembalian}")

        print("\nDATA DENDA")
        print("-" * 60)
        print(f"Akumulasi Denda      : Rp{total_denda:,}")
        print(f"Denda Sudah Lunas    : Rp{denda_lunas:,}")
        print(f"Denda Belum Lunas    : Rp{denda_belum_lunas:,}")

        print("=" * 60)
        print("                  LAPORAN SELESAI")
        print("=" * 60)

def menu_laporan(perpustakaan):

    laporan = LaporanPerpustakaan(
        perpustakaan.daftar_buku,
        perpustakaan.daftar_anggota,
        perpustakaan.daftar_transaksi
    )

    laporan.tampilkan_laporan()