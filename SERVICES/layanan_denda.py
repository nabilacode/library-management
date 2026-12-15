from datetime import date, datetime

from MODELS.konstanta import (DENDA_LUNAS, DENDA_BELUM_LUNAS, DENDA_MENUNGGU,
                              FORMAT_TGL)
from SERVICES.utilitas import format_rupiah


METODE_TUNAI = "tunai"
METODE_QRIS = "qris"


class LayananDenda:
    """Mengatur alur pembayaran denda:
    anggota mengajukan pembayaran -> admin mengonfirmasi/menolak -> receipt."""

    def __init__(self, perpustakaan):
        self._lib = perpustakaan

    def _ambil_transaksi(self, id_transaksi):
        trx = self._lib.cari_transaksi_by_id(id_transaksi)
        if trx is None:
            raise ValueError("Transaksi tidak ditemukan.")
        return trx

    # ---------------- SISI ANGGOTA ----------------
    def tagihan_anggota(self, id_anggota):
        """Denda anggota yang belum lunas, termasuk yang menunggu konfirmasi."""
        return self._lib.denda_belum_lunas(id_anggota)

    def ajukan_pembayaran(self, id_anggota, id_transaksi, metode, nominal):
        trx = self._ambil_transaksi(id_transaksi)
        if trx.id_anggota.lower() != id_anggota.lower():
            raise ValueError("Tagihan ini bukan milik akun Anda.")
        if trx.status_denda == DENDA_MENUNGGU:
            raise ValueError("Pembayaran tagihan ini sedang menunggu konfirmasi admin.")
        if trx.status_denda != DENDA_BELUM_LUNAS:
            raise ValueError("Transaksi ini tidak memiliki denda yang belum lunas.")
        if metode == METODE_QRIS:
            raise ValueError("Pembayaran QRIS belum tersedia. Silakan pilih Tunai.")
        if metode != METODE_TUNAI:
            raise ValueError("Metode pembayaran tidak valid.")
        if nominal != trx.denda:
            raise ValueError(f"Masukkan nominal sesuai tagihan ({format_rupiah(trx.denda)}).")

        trx.status_denda = DENDA_MENUNGGU
        trx.metode_bayar = metode
        trx.nominal_bayar = nominal
        trx.tanggal_ajukan = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._lib.simpan_transaksi()
        return trx

    def riwayat_pembayaran(self, id_anggota=None):
        """Pembayaran yang sudah lunas. Tanpa id_anggota = semua anggota (admin)."""
        return [
            t for t in self._lib.daftar_transaksi
            if t.status_denda == DENDA_LUNAS
            and (id_anggota is None or t.id_anggota.lower() == id_anggota.lower())
        ]

    # ---------------- SISI ADMIN ----------------
    def menunggu_konfirmasi(self):
        return [t for t in self._lib.daftar_transaksi
                if t.status_denda == DENDA_MENUNGGU]

    def konfirmasi_pembayaran(self, id_transaksi, tanggal_bayar=None):
        trx = self._ambil_transaksi(id_transaksi)
        if trx.status_denda != DENDA_MENUNGGU:
            raise ValueError("Transaksi ini tidak sedang menunggu konfirmasi.")
        trx.status_denda = DENDA_LUNAS
        trx.tanggal_bayar = tanggal_bayar or date.today()
        trx.no_receipt = f"RCP-{trx.id_transaksi}"
        self._lib.simpan_transaksi()
        return trx

    def tolak_pembayaran(self, id_transaksi):
        trx = self._ambil_transaksi(id_transaksi)
        if trx.status_denda != DENDA_MENUNGGU:
            raise ValueError("Transaksi ini tidak sedang menunggu konfirmasi.")
        trx.status_denda = DENDA_BELUM_LUNAS
        trx.metode_bayar = None
        trx.nominal_bayar = None
        trx.tanggal_ajukan = None
        self._lib.simpan_transaksi()
        return trx

    # ---------------- RECEIPT ----------------
    def buat_receipt(self, trx):
        anggota = self._lib.cari_anggota_by_id(trx.id_anggota)
        buku = self._lib.cari_buku_by_id(trx.id_buku)
        nama = anggota.nama if anggota else "-"
        judul = buku.judul if buku else trx.id_buku
        tgl = trx.tanggal_bayar.strftime(FORMAT_TGL) if trx.tanggal_bayar else "-"
        dibayar = trx.nominal_bayar if trx.nominal_bayar is not None else trx.denda
        garis = "=" * 44
        return "\n".join([
            garis,
            "STRUK PEMBAYARAN DENDA".center(44),
            "PERPUSTAKAAN".center(44),
            garis,
            f"No. Receipt    : {trx.no_receipt or '-'}",
            f"ID Transaksi   : {trx.id_transaksi}",
            f"Anggota        : {trx.id_anggota} - {nama}",
            f"Buku           : {trx.id_buku} - {judul}"[:44],
            f"Terlambat      : {trx.jumlah_hari_terlambat} hari",
            f"Tanggal Bayar  : {tgl}",
            f"Metode         : {(trx.metode_bayar or '-').upper()}",
            "-" * 44,
            f"Total Denda    : {format_rupiah(trx.denda)}",
            f"Dibayar        : {format_rupiah(dibayar)}",
            f"Status         : LUNAS",
            garis,
            "Terima kasih telah melunasi denda.".center(44),
            garis,
        ])


# ==================================================
# TAMPILAN
# ==================================================

def _label_status(trx):
    if trx.status_denda == DENDA_MENUNGGU:
        return "menunggu konfirmasi"
    if trx.status_denda == DENDA_LUNAS:
        return "lunas"
    return "belum lunas"


def tampil_denda_belum_lunas(lib):
    daftar = lib.denda_belum_lunas()
    print("\n" + "=" * 90)
    print("DENDA BELUM LUNAS".center(90))
    print("=" * 90)
    if not daftar:
        print("  (Tidak ada denda yang belum lunas)")
        print("=" * 90)
        return daftar
    print(f"{'ID Trx':<8}{'Anggota':<26}{'Buku':<8}{'Terlambat':<12}{'Denda':<12}Status")
    print("-" * 90)
    for t in daftar:
        a = lib.cari_anggota_by_id(t.id_anggota)
        nama = f"{t.id_anggota} {a.nama if a else '-'}"
        print(f"{t.id_transaksi:<8}{nama[:24]:<26}{t.id_buku:<8}"
              f"{str(t.jumlah_hari_terlambat) + ' hari':<12}"
              f"{format_rupiah(t.denda):<12}{_label_status(t)}")
    print("-" * 90)
    print(f"Total belum lunas: {format_rupiah(lib.total_denda_belum_lunas())}")
    print("=" * 90)
    return daftar


def tampil_riwayat_pembayaran(lib, id_anggota=None):
    """Dipakai admin (semua anggota) dan anggota (id_anggota diisi)."""
    layanan = LayananDenda(lib)
    daftar = layanan.riwayat_pembayaran(id_anggota)
    print("\n" + "=" * 78)
    print("RIWAYAT PEMBAYARAN DENDA".center(78))
    print("=" * 78)
    if not daftar:
        print("  (Belum ada pembayaran denda yang dikonfirmasi)")
        print("=" * 78)
        return
    print(f"{'No':<4}{'No. Receipt':<14}{'ID Trx':<8}{'Anggota':<10}"
          f"{'Denda':<12}{'Metode':<8}Tanggal Bayar")
    print("-" * 78)
    for i, t in enumerate(daftar, 1):
        tgl = t.tanggal_bayar.strftime(FORMAT_TGL) if t.tanggal_bayar else "-"
        print(f"{i:<4}{(t.no_receipt or '-'):<14}{t.id_transaksi:<8}{t.id_anggota:<10}"
              f"{format_rupiah(t.denda):<12}{(t.metode_bayar or '-').upper():<8}{tgl}")
    print("=" * 78)
    pilih = input("Lihat receipt (No / ID Trx / No. Receipt, Enter = kembali): ").strip()
    if not pilih:
        return
    if pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
        trx = daftar[int(pilih) - 1]
    else:
        trx = next((t for t in daftar
                    if pilih.lower() in (t.id_transaksi.lower(),
                                         (t.no_receipt or "").lower())), None)
    if trx is None:
        print("  ! Receipt tidak ditemukan.")
    else:
        print(layanan.buat_receipt(trx))


def konfirmasi_pembayaran_admin(lib):
    layanan = LayananDenda(lib)
    daftar = layanan.menunggu_konfirmasi()
    print("\n" + "=" * 86)
    print("PEMBAYARAN MENUNGGU KONFIRMASI".center(86))
    print("=" * 86)
    if not daftar:
        print("  (Tidak ada pembayaran yang menunggu konfirmasi)")
        print("=" * 86)
        return
    print(f"{'No':<4}{'ID Trx':<8}{'Anggota':<26}{'Nominal':<12}{'Metode':<8}Diajukan")
    print("-" * 86)
    for i, t in enumerate(daftar, 1):
        a = lib.cari_anggota_by_id(t.id_anggota)
        nama = f"{t.id_anggota} {a.nama if a else '-'}"
        print(f"{i:<4}{t.id_transaksi:<8}{nama[:24]:<26}"
              f"{format_rupiah(t.nominal_bayar or 0):<12}"
              f"{(t.metode_bayar or '-').upper():<8}{t.tanggal_ajukan or '-'}")
    print("=" * 86)

    pilih = input("Pilih nomor pembayaran (Enter = kembali): ").strip()
    if not pilih:
        return
    if pilih.isdigit() and 1 <= int(pilih) <= len(daftar):
        trx = daftar[int(pilih) - 1]
    else:
        trx = next((t for t in daftar
                    if t.id_transaksi.lower() == pilih.lower()), None)
        if trx is None:
            print("  ! Nomor / ID transaksi tidak valid.")
            return

    print(f"\nPembayaran {format_rupiah(trx.nominal_bayar or 0)} "
          f"dari {trx.id_anggota} via {(trx.metode_bayar or '-').upper()}")
    print("1. Konfirmasi (uang sudah diterima)")
    print("2. Tolak")
    aksi = input("Pilih (1/2): ").strip()
    try:
        if aksi == "1":
            trx = layanan.konfirmasi_pembayaran(trx.id_transaksi)
            print("  ✓ Pembayaran dikonfirmasi. Denda berstatus LUNAS.")
            print("    Receipt sudah dikirim ke akun anggota:")
            print(layanan.buat_receipt(trx))
        elif aksi == "2":
            layanan.tolak_pembayaran(trx.id_transaksi)
            print("  ✓ Pembayaran ditolak. Tagihan kembali berstatus BELUM LUNAS.")
        else:
            print("  ! Pilihan tidak valid.")
    except ValueError as e:
        print(f"  ! {e}")


def menu_denda(lib):
    """Menu admin: Pembayaran Denda."""
    while True:
        jumlah = len(LayananDenda(lib).menunggu_konfirmasi())
        notif = f"  🔔 {jumlah} baru" if jumlah else ""
        print("\n=== PEMBAYARAN DENDA ===")
        print("1. Lihat denda belum lunas")
        print(f"2. Konfirmasi pembayaran denda{notif}")
        print("3. Riwayat pembayaran denda")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            tampil_denda_belum_lunas(lib)
        elif pilih == "2":
            konfirmasi_pembayaran_admin(lib)
        elif pilih == "3":
            tampil_riwayat_pembayaran(lib)
        elif pilih == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")