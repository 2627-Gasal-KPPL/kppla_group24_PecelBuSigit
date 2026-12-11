# PecelBuSigit

## About
**PecelBuSigit** adalah aplikasi pemesanan makanan kantin berbasis CLI (Command Line Interface) yang dirancang untuk membantu mahasiswa melihat daftar menu, menambahkan serta mengelola item di keranjang, dan menyelesaikan pesanan secara praktis melalui terminal. Aplikasi ini dikembangkan secara iteratif (Agile) sebagai proyek akhir mata kuliah Konsep Pengembangan Perangkat Lunak.

## Members
- Anggota 1 (NRP: 5025251040) Nurmaida Intan Permadani
- Anggota 2 (NRP: 5025251109) Marveilleux Putra Mahasura

## How to Run
Pastikan Python 3.10 atau lebih baru sudah terpasang dan file `data/menu.json` tersedia di folder proyek.

Jalankan aplikasi dari folder root proyek:

```bash
python src/pecel.py
```

## Example
```
Selamat datang di Aplikasi Pemesanan Pecel Bu Sigit

Perintah tersedia:
  menu       - Menampilkan daftar menu
  add        - Menambahkan item ke keranjang
  cart       - Melihat isi keranjang
  update     - Mengubah jumlah item di keranjang
  remove     - Menghapus item dari keranjang
  clear      - Mengosongkan seluruh isi keranjang
  checkout   - Menyelesaikan pesanan
  exit       - Keluar dari aplikasi

> menu

=== DAFTAR MENU PECEL BU SIGIT ===
1. Nasi Pecel - Rp10.000
2. Es Teh - Rp3.000

> add
Masukkan nomor menu: 1
Masukkan jumlah: 2
2x Nasi Pecel berhasil ditambahkan ke keranjang

> cart

=== ISI KERANJANG ===
1. Nasi Pecel (2x) - Rp20.000
Total: Rp20.000
```