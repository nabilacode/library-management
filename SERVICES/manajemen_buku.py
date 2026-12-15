from MODELS.buku import Buku
from SERVICES.utilitas import pilih_kategori

class ManajemenBuku:

    def __init__(self, perpustakaan):
        self.perpustakaan = perpustakaan

    def tambah_buku(self):
        print("\n" + "=" * 60)
        print("                  TAMBAH DATA BUKU")
        print("=" * 60)

        judul = input("Judul buku       : ").strip()
        penulis = input("Penulis          : ").strip()
        penerbit = input("Penerbit         : ").strip()

        if not judul or not penulis or not penerbit:
            print("\nJudul, penulis, dan penerbit wajib diisi.")
            return

        try:
            tahun = int(input("Tahun terbit     : "))
            stok = int(input("Stok buku        : "))

            if tahun <= 0:
                print("Tahun terbit harus lebih dari 0.")
                return

            if stok < 0:
                print("Stok tidak boleh negatif.")
                return

        except ValueError:
            print("Tahun dan stok harus berupa angka.")
            return

        kategori = pilih_kategori()

        daftar_id = [
            buku.id_buku for buku in self.perpustakaan.daftar_buku
        ]

        id_buku = self.perpustakaan.id_berikutnya("B", daftar_id)

        buku = Buku(
            id_buku, judul, penulis, penerbit, tahun, stok, kategori
        )

        self.perpustakaan.daftar_buku.append(buku)
        self.perpustakaan.simpan_buku()

        print("\n" + "=" * 60)
        print("             DATA BUKU BERHASIL DITAMBAHKAN")
        print(f"             ID Buku : {id_buku}")
        print("=" * 60)

    def tampilkan_buku(self):
        print("\n" + "=" * 121)
        print("                              DAFTAR DATA BUKU")
        print("=" * 121)

        daftar = self.perpustakaan.daftar_buku

        if not daftar:
            print("Belum ada data buku.")
            return

        print(
            f"{'ID':<8}"
            f"{'JUDUL':<30}"
            f"{'PENULIS':<25}"
            f"{'PENERBIT':<30}"
            f"{'TAHUN':<10}"
            f"{'KATEGORI':<13}"
            f"{'STOK':>5}"
        )

        print("-" * 121)

        for buku in daftar:
            print(
                f"{buku.id_buku:<8}"
                f"{buku.judul[:28]:<30}"
                f"{buku.penulis[:23]:<25}"
                f"{buku.penerbit[:28]:<30}"
                f"{buku.tahun_terbit:<10}"
                f"{buku.kategori:<13}"
                f"{buku.stok:>5}"
            )

        print("=" * 121)
        print(f"Total buku: {len(daftar)}")

    def cari_buku(self):
        print("\n=== CARI DATA BUKU ===")

        id_buku = input("Masukkan ID buku: ").strip()
        buku = self.perpustakaan.cari_buku_by_id(id_buku)

        if buku is None:
            print("Buku tidak ditemukan.")
            return

        print("\nData buku ditemukan:")
        print("-" * 60)
        print(f"ID Buku      : {buku.id_buku}")
        print(f"Judul        : {buku.judul}")
        print(f"Penulis      : {buku.penulis}")
        print(f"Penerbit     : {buku.penerbit}")
        print(f"Tahun Terbit : {buku.tahun_terbit}")
        print(f"Kategori     : {buku.kategori}")
        print(f"Stok         : {buku.stok}")
        print("-" * 60)

    def ubah_buku(self):
        print("\n=== UBAH DATA BUKU ===")

        id_buku = input("Masukkan ID buku: ").strip()
        buku = self.perpustakaan.cari_buku_by_id(id_buku)

        if buku is None:
            print("Buku tidak ditemukan.")
            return

        print("\nData buku saat ini:")
        print(f"Judul        : {buku.judul}")
        print(f"Penulis      : {buku.penulis}")
        print(f"Penerbit     : {buku.penerbit}")
        print(f"Tahun Terbit : {buku.tahun_terbit}")
        print(f"Kategori     : {buku.kategori}")
        print(f"Stok         : {buku.stok}")

        print("\nKosongkan input jika tidak ingin mengubah data.")

        judul = input("Judul baru        : ").strip()
        penulis = input("Penulis baru      : ").strip()
        penerbit = input("Penerbit baru     : ").strip()
        tahun_input = input("Tahun terbit baru : ").strip()
        stok_input = input("Stok baru         : ").strip()
        print("Kategori baru (Enter = tidak diubah):")
        kategori = pilih_kategori(boleh_kosong=True)

        try:
            tahun = int(tahun_input) if tahun_input else None
            stok = int(stok_input) if stok_input else None

            if tahun is not None and tahun <= 0:
                print("Tahun terbit harus lebih dari 0.")
                return

            if stok is not None and stok < 0:
                print("Stok tidak boleh negatif.")
                return

            buku.ubah_data(
                judul=judul or None,
                penulis=penulis or None,
                penerbit=penerbit or None,
                tahun_terbit=tahun,
                stok=stok,
                kategori=kategori
            )

            self.perpustakaan.simpan_buku()
            print("\nData buku berhasil diperbarui.")

        except ValueError:
            print("Tahun dan stok harus berupa angka yang valid.")

    def hapus_buku(self):
        print("\n=== HAPUS DATA BUKU ===")

        id_buku = input("Masukkan ID buku: ").strip()
        buku = self.perpustakaan.cari_buku_by_id(id_buku)

        if buku is None:
            print("Buku tidak ditemukan.")
            return

        masih_dipinjam = any(
            transaksi.id_buku.lower() == id_buku.lower()
            and transaksi.status == "dipinjam"
            for transaksi in self.perpustakaan.daftar_transaksi
        )

        if masih_dipinjam:
            print(
                "Buku tidak dapat dihapus karena "
                "masih dalam peminjaman."
            )
            return

        konfirmasi = input(
            f"Yakin ingin menghapus '{buku.judul}'? (y/n): "
        ).strip().lower()

        if konfirmasi == "y":
            self.perpustakaan.daftar_buku.remove(buku)
            self.perpustakaan.simpan_buku()
            print("Data buku berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")


def menu_buku(perpustakaan):
    manajemen = ManajemenBuku(perpustakaan)

    while True:
        print("\n" + "=" * 45)
        print("           MANAJEMEN DATA BUKU")
        print("=" * 45)
        print("1. Tambah Buku")
        print("2. Tampilkan Semua Buku")
        print("3. Cari Buku")
        print("4. Ubah Data Buku")
        print("5. Hapus Buku")
        print("6. Kembali ke Menu Utama")
        print("=" * 45)

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            manajemen.tambah_buku()

        elif pilihan == "2":
            manajemen.tampilkan_buku()

        elif pilihan == "3":
            manajemen.cari_buku()

        elif pilihan == "4":
            manajemen.ubah_buku()

        elif pilihan == "5":
            manajemen.hapus_buku()

        elif pilihan == "6":
            break

        else:
            print("Pilihan tidak valid. Silakan pilih 1-6.")