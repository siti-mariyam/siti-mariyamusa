## Perpustakaan mini

## Identitas
* **Nama Lengkap :** SITI MARIYAM 
* **Kelas :** 10_PPLG
* **Absen :** 33

## Deskripsi Aplikasi
Aplikasi Perpustakaan Mini adalah program berbasis terminal untuk mengelola data buku dan transaksi peminjaman di perpustakaan. Data buku disimpan menggunakan array yang memuat kode buku, judul, penulis, tahun terbit, kategori (Fiksi / Non Fiksi), dan status buku (Tersedia atau Dipinjam).Aplikasi ini juga mencatat nama peminjam dan tanggal pinjam saat peminjaman, serta mengecek keterlambatan dan menampilkan sanksi / denda saat pengembalian.

## Fitur dan keterangan
* **Tambah Data Buku :** Input kode, judul, penulis, tahun terbit, dan kategori buku baru. Status otomatis diatur menjadi Tersedia, lalu data disimpan.
* **Tampilkan Data Buku :** Melihat semua data buku yang tersimpan dalam array beserta statusnya, yaitu Tersedia atau Dipinjam.
* **Ubah Data Buku :** Mengubah data buku berdasarkan kode buku. Data yang diubah adalah judul, penulis, tahun terbit, dan kategori, tanpa mengubah status buku.
* **Hapus Data Buku :** Menghapus data buku dari array berdasarkan kode buku. Penghapusan ditolak jika buku sedang Dipinjam.
* **Peminjaman Buku :** Input nama buku, nama peminjam, dan tanggal pinjam. Jika buku tidak ditemukan atau sedang dipinjam, peminjaman gagal. Jika buku tersedia, status diubah menjadi Dipinjam.
* **Pengembalian Buku :** Input nama buku, nama peminjam, dan tanggal kembali. Cek terlambat, tampilkan denda, status kembali Tersedia.

## Mockup
### Menu Utama
![](UI-PERPUS-MINI-1.png)
### pilih menu buku
![](UI-2.png)
### tambah data buku
![](UI-3.png)
### data buku
![](UI-4.png)
### ubah data buku
![](UI-5.png)
### hapus data buku
![](UI-6.png)
### peminjaman buku
![](UI-7.png)
### pengembalian buku
![](UI-8.png)

## USE CASE DIAGRAM
![](useces.png)

## Output
![](output.png)
##
![](output-2.png)
