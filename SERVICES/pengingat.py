from datetime import date

from MODELS.konstanta import BATAS_PENGINGAT_HARI, DENDA_PER_HARI
from SERVICES.utilitas import format_rupiah

def ambil_pengingat(lib, id_anggota, hari_ini=None):
    hari_ini = hari_ini or date.today()
    terlambat, dekat = [], []
    for t in lib.pinjaman_aktif_anggota(id_anggota):
        buku = lib.cari_buku_by_id(t.id_buku)
        judul = buku.judul if buku else t.id_buku
        sisa = (t.tanggal_jatuh_tempo - hari_ini).days
        if sisa < 0:
            hari = -sisa
            terlambat.append(
                f"TERLAMBAT {hari} hari: '{judul}' ({t.id_transaksi}). "
                f"Denda berjalan {format_rupiah(hari * DENDA_PER_HARI)}. "
                "Segera kembalikan.")
        elif sisa == 0:
            dekat.append((sisa, f"Jatuh tempo HARI INI: '{judul}' ({t.id_transaksi})."))
        elif sisa <= BATAS_PENGINGAT_HARI:
            dekat.append((sisa, f"Jatuh tempo {sisa} hari lagi: '{judul}' "
                                f"({t.id_transaksi}, {t.tanggal_jatuh_tempo})."))
    hasil = list(terlambat)
    hasil += [teks for _, teks in sorted(dekat)]
    total_denda = lib.total_denda_belum_lunas(id_anggota)
    if total_denda > 0:
        hasil.append(f"Denda belum lunas {format_rupiah(total_denda)}. "
                     "Bayar tunai atau QRIS ke admin.")
    return hasil

def tampilkan_pengingat(lib, anggota):
    daftar = ambil_pengingat(lib, anggota.id_anggota)
    print("\n" + "=" * 70)
    print("PENGINGAT JATUH TEMPO".center(70))
    print("=" * 70)
    if not daftar:
        print("  Tidak ada pengingat. Semua aman 👍")
    for i, teks in enumerate(daftar, 1):
        print(f"  🔔 {i}. {teks}")
    print("=" * 70)
