from datetime import date

from MODELS.peminjaman import Peminjaman
from MODELS.konstanta import MAKS_PINJAM, FORMAT_TGL
from SERVICES.utilitas import input_wajib, input_tanggal, format_rupiah

class LayananPeminjaman:
    def __init__(self, perpustakaan):
        self._lib = perpustakaan

    def pinjam(self, id_anggota, daftar_id_buku, tanggal_pinjam=None):
        lib = self._lib
        tanggal_pinjam = tanggal_pinjam or date.today()
        if lib.cari_anggota_by_id(id_anggota) is None:
            raise ValueError("Anggota belum terdaftar.")
        tunggakan = lib.total_denda_belum_lunas(id_anggota)
        if tunggakan > 0:
            raise ValueError(
                f"Masih ada denda belum lunas {format_rupiah(tunggakan)}. "
                "Silakan bayar ke admin terlebih dahulu.")
        sisa = MAKS_PINJAM - lib.hitung_pinjaman_aktif(id_anggota)
        if sisa <= 0:
            raise ValueError(f"Batas peminjaman {MAKS_PINJAM} buku sudah tercapai.")
        if len(daftar_id_buku) > sisa:
            raise ValueError(f"Sisa kuota pinjam anggota hanya {sisa} buku, "
                             f"sedangkan diminta {len(daftar_id_buku)}.")
        berhasil, gagal = [], []
        for id_buku in daftar_id_buku:
            id_trx = lib.id_berikutnya("T", [t.id_transaksi for t in lib.daftar_transaksi])
            pinjam = Peminjaman(id_trx, id_anggota, id_buku, tanggal_pinjam)
            try:
                pinjam.proses(lib)
            except ValueError as e:
                gagal.append((id_buku, str(e)))
                continue
            lib.daftar_transaksi.append(pinjam)
            berhasil.append(pinjam)
        if berhasil:
            lib.simpan_transaksi()
            lib.simpan_buku()
        return berhasil, gagal


def menu_peminjaman(lib):
    print("\n=== PEMINJAMAN BUKU ===")
    id_a = input_wajib("ID anggota: ")
    anggota = lib.cari_anggota_by_id(id_a)
    if anggota is None:
        print("  ! Anggota belum terdaftar.")
        return
    aktif = lib.hitung_pinjaman_aktif(id_a)
    print(f"Anggota : {anggota.nama} | Pinjaman aktif: {aktif}/{MAKS_PINJAM}")
    if aktif >= MAKS_PINJAM:
        print(f"  ! Batas peminjaman {MAKS_PINJAM} buku sudah tercapai.")
        return
    tersedia = [b for b in lib.daftar_buku if b.stok > 0]
    if not tersedia:
        print("  (Tidak ada buku yang tersedia)")
        return
    print("Buku tersedia:")
    for b in tersedia:
        print("  " + b.tampilkan_info())
    teks = input_wajib("ID buku (pisahkan dengan koma bila lebih dari satu): ")
    daftar_id = list(dict.fromkeys(i.strip() for i in teks.split(",") if i.strip()))
    tgl = input_tanggal("Tanggal pinjam (YYYY-MM-DD, Enter = hari ini): ")
    try:
        berhasil, gagal = LayananPeminjaman(lib).pinjam(id_a, daftar_id, tgl)
    except ValueError as e:
        print(f"  ! {e}")
        return
    for p in berhasil:
        print(f"  ✓ {p.id_transaksi}: {p.id_buku} dipinjam, jatuh tempo "
              f"{p.tanggal_jatuh_tempo.strftime(FORMAT_TGL)}")
    for id_buku, alasan in gagal:
        print(f"  ✗ {id_buku}: {alasan}")
