daftar_kode = ["B001", "B002", "B003"]
daftar_judul = ["Laskar Pelangi", "Dilan 1990", "Matematika Dasar"]
daftar_penulis = ["Andrea Hirata", "Pidi Baiq", "Tim Akademik"]
daftar_tahun = ["2005", "2014", "2020"]
daftar_kategori = ["Fiksi", "Fiksi", "Non Fiksi"]
daftar_status = ["Tersedia", "Tersedia", "Tersedia"]
daftar_peminjam = ["-", "-", "-"]
daftar_tgl_pinjam = ["-", "-", "-"]
jumlah_buku = 3

# --- FUNGSI 1: PILIH KATEGORI ---
def pilih_kategori():
  print("Pilih Kategori:")
  print("1. Fiksi")
  print("2. Non Fiksi")
  pilih = input("Pilih Kategori (1/2): ")
  if pilih == "2":
    return "Non Fiksi"
  return "Fiksi"

# --- FUNGSI 2: CARI BUKU ---
# Kalau ketemu, kembalikan index-nya
# Kalau tidak ketemu, kembalikan -1
def cari_buku(kode_cari):
  i = 0
  while i < jumlah_buku:
    if daftar_kode[i].lower() == kode_cari.lower():
      return i
    i += 1
  return -1

# --- FUNGSI 3: HITUNG DENDA ---
# Batas pinjam 7 hari, denda Rp 5000 / hari telat
def hitung_denda(lama_pinjam):
  if lama_pinjam > 7:
    telat = lama_pinjam - 7
    denda = telat * 5000
    return telat, denda
  return 0, 0

while True:
  print("\n==================================================")
  print("         APLIKASI PERPUSTAKAAN MINI               ")
  print("==================================================")
  print("1. Tambah Data Buku")
  print("2. Tampilkan Data Buku")
  print("3. Ubah Data Buku")
  print("4. Hapus Data Buku")
  print("5. Peminjaman Buku")
  print("6. Pengembalian Buku & Cek Denda")
  print("7. Keluar Aplikasi")
  print("==================================================")

  pilihan = input("Silakan pilih menu (1-7): ")

  if pilihan == "1":
    print("\n--- TAMBAH DATA BUKU ---")
    if jumlah_buku >= 10:
      print("Perpustakaan penuh! Maksimal 10 buku.")
    else:
      kode = input("Masukkan Kode Buku    : ")
      judul = input("Masukkan Judul Buku   : ")
      penulis = input("Masukkan Penulis      : ")
      tahun = input("Masukkan Tahun Terbit : ")
      kategori = pilih_kategori()
      daftar_kode.append(kode)
      daftar_judul.append(judul)
      daftar_penulis.append(penulis)
      daftar_tahun.append(tahun)
      daftar_kategori.append(kategori)
      daftar_status.append("Tersedia")
      daftar_peminjam.append("-")
      daftar_tgl_pinjam.append("-")
      jumlah_buku += 1
      print(
          f"Berhasil! Buku '{judul}' Kategori {kategori} telah ditambahkan."
      )

  elif pilihan == "2":
    print(
        "\n======================= DAFTAR BUKU PERPUSTAKAAN"
        " ======================="
    )
    if jumlah_buku == 0:
      print("Belum ada data buku.")
    else:
      i = 0
      while i < jumlah_buku:
        print(f"\n--- Buku ke-{i+1} ---")
        print(f"Kode       : {daftar_kode[i]}")
        print(f"Judul      : {daftar_judul[i]}")
        print(f"Penulis    : {daftar_penulis[i]}")
        print(f"Tahun      : {daftar_tahun[i]}")
        print(f"Kategori   : {daftar_kategori[i]}")
        print(f"Status     : {daftar_status[i]}")
        print(f"Peminjam   : {daftar_peminjam[i]}")
        print(f"Tgl Pinjam : {daftar_tgl_pinjam[i]}")
        i += 1
    print("=" * 70)

  elif pilihan == "3":
    print("\n--- UBAH DATA BUKU ---")
    kode_cari = input("Masukkan Kode Buku yang ingin diubah: ")
    i = cari_buku(kode_cari)
    if i == -1:
      print("Kesalahan: Buku tidak ditemukan.")
    else:
      print(f"Buku ditemukan: {daftar_judul[i]}")
      judul_baru = input(f"Judul baru [{daftar_judul[i]}]: ")
      penulis_baru = input(f"Penulis baru [{daftar_penulis[i]}]: ")
      tahun_baru = input(f"Tahun baru [{daftar_tahun[i]}]: ")
      ubah_kat = input("Ubah kategori? (Ya/Tidak): ").lower()
      if ubah_kat == "ya":
        daftar_kategori[i] = pilih_kategori()
      if judul_baru != "":
        daftar_judul[i] = judul_baru
      if penulis_baru != "":
        daftar_penulis[i] = penulis_baru
      if tahun_baru != "":
        daftar_tahun[i] = tahun_baru
      print("Data buku berhasil diperbarui!")

  elif pilihan == "4":
    print("\n--- HAPUS DATA BUKU ---")
    kode_cari = input("Masukkan Kode Buku yang ingin dihapus: ")
    i = cari_buku(kode_cari)
    if i == -1:
      print("Kesalahan: Buku tidak ditemukan.")
    elif daftar_status[i] == "Dipinjam":
      print(
          "Peringatan: Buku 'Dipinjam' tidak boleh dihapus sebelum dikembalikan!"
      )
    else:
      daftar_kode.pop(i)
      daftar_judul.pop(i)
      daftar_penulis.pop(i)
      daftar_tahun.pop(i)
      daftar_kategori.pop(i)
      daftar_status.pop(i)
      daftar_peminjam.pop(i)
      daftar_tgl_pinjam.pop(i)
      jumlah_buku -= 1
      print(f"Buku {kode_cari} berhasil dihapus.")

  elif pilihan == "5":
    print("\n--- PEMINJAMAN BUKU ---")
    kode_cari = input("Masukkan Kode Buku yang ingin dipinjam: ")
    i = cari_buku(kode_cari)
    if i == -1:
      print("Kesalahan: Buku tidak ditemukan.")
    elif daftar_status[i] == "Dipinjam":
      print("Maaf, buku ini sedang dipinjam orang lain.")
    else:
      nama_peminjam = input("Masukkan Nama Peminjam : ")
      tgl_pinjam = input("Masukkan Tanggal Pinjam (cth: 01-12-2026): ")
      daftar_status[i] = "Dipinjam"
      daftar_peminjam[i] = nama_peminjam
      daftar_tgl_pinjam[i] = tgl_pinjam
      print(
          f"\nPeminjaman Berhasil!\nNama Buku  : {daftar_judul[i]}\nPeminjam   :"
          f" {nama_peminjam}\nTgl Pinjam : {tgl_pinjam}"
      )

  elif pilihan == "6":
    print("\n--- PENGEMBALIAN BUKU & CEK DENDA ---")
    kode_cari = input("Masukkan Kode Buku yang ingin dikembalikan: ")
    i = cari_buku(kode_cari)
    if i == -1:
      print("Kesalahan: Buku tidak ditemukan.")
    elif daftar_status[i] == "Tersedia":
      print(
          "Informasi: Buku ini tidak sedang dipinjam (sudah berstatus"
          " Tersedia)."
      )
    else:
      tgl_kembali = input("Masukkan Tanggal Pengembalian (cth: 10-12-2026): ")
      lama_pinjam = int(input("Meminjam berapa lama (dalam satuan hari)?: "))
      telat, denda = hitung_denda(lama_pinjam)
      print("\n========================================")
      print("      STRUK / BUKTI PENGEMBALIAN        ")
      print("========================================")
      print(f"Nama Buku           : {daftar_judul[i]}")
      print(f"Nama Peminjam       : {daftar_peminjam[i]}")
      print(f"Tanggal Peminjaman  : {daftar_tgl_pinjam[i]}")
      print(f"Tanggal Pengembalian: {tgl_kembali}")
      print(f"Lama Peminjaman     : {lama_pinjam} hari")
      if telat > 0:
        print(f"Status Keterlambatan: TERLAMBAT ({telat} hari)")
        print(f"Total Denda         : Rp {denda}")
      else:
        print("Status Keterlambatan: TEPAT WAKTU")
        print("Total Denda         : Rp 0")
      print("========================================")
      daftar_status[i] = "Tersedia"
      daftar_peminjam[i] = "-"
      daftar_tgl_pinjam[i] = "-"
      print("Buku berhasil dikembalikan dan status kembali Tersedia.")

  elif pilihan == "7":
    konfirmasi = input("Apakah Anda yakin ingin keluar? (Ya/Tidak): ")
    if konfirmasi.lower() == "ya":
      print("\nTerima kasih telah menggunakan Aplikasi Perpustakaan Mini!")
      break
    else:
      print("Kembali ke Menu Utama...")
  else:
    print("Pilihan tidak valid! Masukkan angka 1 sampai 7.")