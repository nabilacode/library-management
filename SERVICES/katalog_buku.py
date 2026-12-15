
from SERVICES.utilitas import input_wajib


def tampilkan_katalog(daftar, judul="DAFTAR BUKU"):
    lebar = 100

    print("\n")
    print("=" * lebar)
    print(judul.center(lebar))
    print("KATALOG PERPUSTAKAAN".center(lebar))
    print("=" * lebar)

    if not daftar:
        print("\n")
        print("BELUM ADA DATA BUKU".center(lebar))
        print("Belum ada koleksi buku yang dapat ditampilkan.".center(lebar))
        print("\n")
        print("-" * lebar)
        print("Total koleksi: 0 buku")
        print("=" * lebar)
        return

    print(
        f"{'ID':<8}"
        f"{'JUDUL':<25}"
        f"{'PENULIS':<22}"
        f"{'PENERBIT':<22}"
        f"{'TAHUN':<8}"
        f"{'STOK':>6}"
        f"{'STATUS':>9}"
    )

    print("-" * lebar)

    for buku in daftar:
        status = "Tersedia" if buku.stok > 0 else "Habis"

        print(
            f"{buku.id_buku:<8}"
            f"{buku.judul[:23]:<25}"
            f"{buku.penulis[:20]:<22}"
            f"{buku.penerbit[:20]:<22}"
            f"{buku.tahun_terbit:<8}"
            f"{buku.stok:>6}"
            f"{status:>9}"
        )

    print("-" * lebar)
    print(f"Total koleksi: {len(daftar)} buku")
    print("=" * lebar)


def lihat_semua_buku(lib):
    tampilkan_katalog(lib.daftar_buku)


def cari_buku(lib):
    print("\n" + "=" * 60)
    print("PENCARIAN BUKU".center(60))
    print("=" * 60)

    kata = input_wajib(
        "Masukkan ID / judul / penulis / penerbit: "
    )

    hasil = lib.cari_buku_kata_kunci(kata)

    tampilkan_katalog(
        hasil,
        f"HASIL PENCARIAN: {kata}"
    )
