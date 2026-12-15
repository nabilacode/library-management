from MODELS.konstanta import (MAKS_PINJAM, FORMAT_TGL, DENDA_LUNAS,
                              DENDA_MENUNGGU)
from SERVICES.katalog_buku import lihat_semua_buku, cari_buku
from SERVICES.layanan_peminjaman import LayananPeminjaman
from SERVICES.manajemen_anggota import ManajemenAnggota
from SERVICES.layanan_denda import (LayananDenda, tampil_riwayat_pembayaran,
                                    METODE_TUNAI)
from SERVICES.pengingat import ambil_pengingat, tampilkan_pengingat
from SERVICES.utilitas import (format_rupiah, input_wajib, input_telepon,
                               input_password)

def _jumlah_notif(lib, anggota):
    return len(ambil_pengingat(lib, anggota.id_anggota))

def banner_notifikasi(lib, anggota):
    n = _jumlah_notif(lib, anggota)
    if n:
        print(f"\n🔔 Anda punya {n} pengingat. Buka menu Pengingat untuk melihatnya.")

def pinjam_buku(lib, anggota):
    print("\n=== PINJAM BUKU ===")
    aktif = lib.hitung_pinjaman_aktif(anggota.id_anggota)
    print(f"Pinjaman aktif: {aktif}/{MAKS_PINJAM}")
    tunggakan = lib.total_denda_belum_lunas(anggota.id_anggota)
    if tunggakan > 0:
        print(f"  ! Denda belum lunas {format_rupiah(tunggakan)}. "
              "Lunasi dulu lewat menu Tagihan Denda Saya.")
        return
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
    try:
        berhasil, gagal = LayananPeminjaman(lib).pinjam(anggota.id_anggota, daftar_id)
    except ValueError as e:
        print(f"  ! {e}")
        return
    for p in berhasil:
        print(f"  ✓ {p.id_transaksi}: {p.id_buku} dipinjam, jatuh tempo "
              f"{p.tanggal_jatuh_tempo.strftime(FORMAT_TGL)}")
    for id_buku, alasan in gagal:
        print(f"  ✗ {id_buku}: {alasan}")


def riwayat_peminjaman(lib, anggota):
    daftar = lib.transaksi_anggota(anggota.id_anggota)
    print("\n" + "=" * 86)
    print("RIWAYAT PEMINJAMAN BUKU".center(86))
    print("=" * 86)
    if not daftar:
        print("  (Belum ada transaksi)")
    else:
        print(f"{'ID Trx':<8}{'Buku':<8}{'Pinjam':<12}{'Jatuh Tempo':<13}"
              f"{'Kembali':<12}{'Status':<14}Denda")
        print("-" * 86)
        for t in daftar:
            denda = "-"
            if t.denda > 0:
                if t.status_denda == DENDA_LUNAS:
                    ket = "lunas"
                elif t.status_denda == DENDA_MENUNGGU:
                    ket = "menunggu"
                else:
                    ket = "belum lunas"
                denda = f"{format_rupiah(t.denda)} ({ket})"
            print(f"{t.id_transaksi:<8}{t.id_buku:<8}"
                  f"{t.tanggal_pinjam.strftime(FORMAT_TGL):<12}"
                  f"{t.tanggal_jatuh_tempo.strftime(FORMAT_TGL):<13}"
                  f"{(t.tanggal_kembali.strftime(FORMAT_TGL) if t.tanggal_kembali else '-'):<12}"
                  f"{t.status:<14}{denda}")
    print("=" * 86)

def pinjaman_saya(lib, anggota):
    while True:
        print("\n=== PINJAMAN & RIWAYAT SAYA ===")
        print("1. Riwayat Peminjaman Buku")
        print("2. Riwayat Pembayaran (Receipt)")
        print("0. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            riwayat_peminjaman(lib, anggota)
        elif pilih == "2":
            tampil_riwayat_pembayaran(lib, anggota.id_anggota)
        elif pilih == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


def _input_nominal_tunai(tagihan):
    """Minta nominal sampai PAS dengan tagihan. Return None jika dibatalkan."""
    while True:
        teks = input(f"Masukkan nominal {format_rupiah(tagihan)} "
                     "(0 = batal): Rp").strip()
        teks = teks.replace(".", "").replace(",", "")
        if teks == "0":
            return None
        if not teks.isdigit() or int(teks) != tagihan:
            print(f"  ! Masukkan nominal sesuai tagihan ({format_rupiah(tagihan)}).")
            continue
        return int(teks)


def denda_saya(lib, anggota):
    layanan = LayananDenda(lib)
    tagihan = layanan.tagihan_anggota(anggota.id_anggota)
    print("\n" + "=" * 70)
    print("TAGIHAN DENDA SAYA".center(70))
    print("=" * 70)
    if not tagihan:
        print("  Tidak ada denda yang belum lunas.")
        print("=" * 70)
        return
    print(f"{'No':<4}{'ID Trx':<8}{'Buku':<8}{'Terlambat':<12}{'Denda':<12}Status")
    print("-" * 70)
    for i, t in enumerate(tagihan, 1):
        status = ("menunggu konfirmasi" if t.status_denda == DENDA_MENUNGGU
                  else "belum lunas")
        print(f"{i:<4}{t.id_transaksi:<8}{t.id_buku:<8}"
              f"{str(t.jumlah_hari_terlambat) + ' hari':<12}"
              f"{format_rupiah(t.denda):<12}{status}")
    print("-" * 70)
    print(f"Total: {format_rupiah(lib.total_denda_belum_lunas(anggota.id_anggota))}")
    print("=" * 70)

    pilih = input("Pilih nomor tagihan yang akan dibayar (Enter = kembali): ").strip()
    if not pilih:
        return
    
    if pilih.isdigit() and 1 <= int(pilih) <= len(tagihan):
        trx = tagihan[int(pilih) - 1]
    else:
        trx = next((t for t in tagihan
                    if t.id_transaksi.lower() == pilih.lower()), None)
        if trx is None:
            print("  ! Nomor / ID transaksi tidak valid.")
            return
    if trx.status_denda == DENDA_MENUNGGU:
        print("  ! Pembayaran tagihan ini sedang menunggu konfirmasi admin.")
        return

    while True:
        print(f"\nTagihan {trx.id_transaksi}: {format_rupiah(trx.denda)}")
        print("Metode pembayaran:")
        print("1. QRIS")
        print("2. Tunai")
        print("0. Batal")
        metode = input("Pilih (0-2): ").strip()
        if metode == "1":
            print("  ! Maaf, pembayaran QRIS belum tersedia. Silakan pilih Tunai.")
            continue
        if metode == "2":
            break
        if metode == "0":
            print("  Pembayaran dibatalkan.")
            return
        print("  ! Pilihan tidak valid.")

    nominal = _input_nominal_tunai(trx.denda)
    if nominal is None:
        print("  Pembayaran dibatalkan.")
        return
    if input("Kirim pembayaran? (y/n): ").strip().lower() != "y":
        print("  Pembayaran dibatalkan.")
        return
    try:
        layanan.ajukan_pembayaran(anggota.id_anggota, trx.id_transaksi,
                                  METODE_TUNAI, nominal)
    except ValueError as e:
        print(f"  ! {e}")
        return
    print("  ✓ Pembayaran terkirim. Serahkan uang tunai ke petugas perpustakaan,")
    print("    lalu tunggu admin mengonfirmasi. Receipt akan muncul di menu")
    print("    Pinjaman & Riwayat Saya > Riwayat Pembayaran.")

def profil(lib, anggota):
    manajer = ManajemenAnggota(lib)
    while True:
        print("\n=== PROFIL SAYA ===")
        print(f"ID        : {anggota.id_anggota}")
        print(f"Nama      : {anggota.nama}")
        print(f"Alamat    : {anggota.alamat}")
        print(f"Telepon   : {anggota.no_telepon}")
        print(f"Username  : {anggota.username}")
        print("1. Ubah data diri\n2. Ganti password\n0. Kembali")
        pilih = input("Pilih: ").strip()
        try:
            if pilih == "1":
                print("  (Kosongkan input untuk mempertahankan data lama)")
                nama = input("Nama baru: ").strip()
                alamat = input("Alamat baru: ").strip()
                telp = input_telepon("No. telepon baru: ", boleh_kosong=True)
                manajer.ubah(anggota.id_anggota, nama, alamat, telp)
                print("  ✓ Data diperbarui.")
            elif pilih == "2":
                if not anggota.cek_password(input_password("Password lama : ")):
                    print("  ! Password lama salah.")
                    continue
                baru = input_password("Password baru : ")
                manajer.validasi_password(baru)
                if input_password("Ulangi        : ") != baru:
                    print("  ! Konfirmasi password tidak cocok.")
                    continue
                anggota.set_password(baru)
                lib.simpan_anggota()
                print("  ✓ Password diganti.")
            elif pilih == "0":
                return
            else:
                print("  ! Pilihan tidak valid.")
        except ValueError as e:
            print(f"  ! {e}")

def menu_anggota_login(lib, anggota):
    while True:
        n = _jumlah_notif(lib, anggota)
        notif = f"  🔔 {n} baru" if n else ""
        print("\n" + "=" * 53)
        print(f"MENU ANGGOTA - {anggota.nama}".center(53))
        print("=" * 53)
        print("1. Lihat Daftar Buku")
        print("2. Cari Buku")
        print("3. Pinjam Buku")
        print("4. Pinjaman & Riwayat Saya")
        print("5. Tagihan Denda Saya")
        print(f"6. Pengingat Jatuh Tempo{notif}")
        print("7. Profil Saya")
        print("8. Logout")
        print("=" * 53)
        pilih = input("Pilih menu (1-8): ").strip()
        if pilih == "1":
            lihat_semua_buku(lib)
        elif pilih == "2":
            cari_buku(lib)
        elif pilih == "3":
            pinjam_buku(lib, anggota)
        elif pilih == "4":
            pinjaman_saya(lib, anggota)
        elif pilih == "5":
            denda_saya(lib, anggota)
        elif pilih == "6":
            tampilkan_pengingat(lib, anggota)
        elif pilih == "7":
            profil(lib, anggota)
        elif pilih == "8":
            print("\nBerhasil logout.")
            return
        else:
            print("\nPilihan tidak valid. Silakan pilih 1-8.")