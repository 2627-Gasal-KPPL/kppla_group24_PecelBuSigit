# Desain: PecelBuSigit

## Daftar Perintah
Saat aplikasi pertama kali dijalankan dan setiap kali satu perintah selesai dieksekusi, sistem menampilkan daftar perintah yang tersedia sebelum memunculkan prompt input `> `. Seluruh perintah dijalankan secara interaktif tanpa argumen tambahan pada baris perintah:

| Perintah | Kegunaan | Contoh |
| --- | --- | --- |
| `menu` | Menampilkan daftar menu makanan dan minuman beserta harganya | `menu` |
| `add` | Meminta nomor menu dan jumlah secara bertahap untuk ditambahkan ke keranjang | `add` |
| `cart` | Menampilkan daftar item di keranjang, subtotal, dan total harga | `cart` |
| `update` | Menampilkan isi keranjang, lalu meminta nomor item dan jumlah baru untuk memperbarui pesanan | `update` |
| `remove` | Menampilkan isi keranjang, lalu meminta nomor item dan jumlah yang ingin dihapus dari keranjang | `remove` |
| `clear` | Meminta konfirmasi (`y/n`) untuk mengosongkan seluruh isi keranjang | `clear` |
| `checkout` | Menampilkan ringkasan pesanan, total harga, dan konfirmasi (`y/n`) untuk menyelesaikan pesanan | `checkout` |
| `exit` | Meminta konfirmasi (`y/n`) untuk menutup aplikasi CLI | `exit` |

## Penyimpanan Data
1. **Data Menu (File Eksternal):**
   Daftar menu disimpan secara permanen di `data/menu.json` dan dimuat satu kali saat aplikasi dijalankan:
   ```json
   [
     {"id": 1, "name": "Nasi Pecel Biasa", "price": 10000},
     {"id": 2, "name": "Nasi Pecel Telur", "price": 13000},
     {"id": 3, "name": "Es Teh Manis", "price": 4000}
   ]
   ```

2. **Data Keranjang (Memori Sementara):**
   Data keranjang disimpan sementara di memori (`list` of `dict`) selama sesi aplikasi berjalan dan otomatis dikosongkan setelah `checkout` atau saat aplikasi ditutup:
   ```json
   [
     {"menu_id": 1, "name": "Nasi Pecel Biasa", "price": 10000, "qty": 2}
   ]
   ```

## Struktur Kode
| Fungsi | Tugas | Kebutuhan |
| --- | --- | --- |
| `load_menu()` | Membaca dan memuat daftar menu dari `data/menu.json` saat aplikasi dibuka | R6 |
| `show_menu()` | Menampilkan daftar menu dan harga ke terminal | R1 |
| `add_to_cart()` | Memvalidasi nomor menu dan jumlah, lalu menambahkan item ke keranjang | R2 |
| `view_cart()` | Menghitung subtotal dan menampilkan isi keranjang beserta total harga | R3 |
| `update_cart()` | Menampilkan isi keranjang dan mengubah jumlah item tertentu di dalamnya | R4 |
| `remove_from_cart()` | Menampilkan isi keranjang dan menghapus satu item tertentu dari dalamnya | R4 |
| `clear_cart()` | Mengosongkan seluruh isi keranjang setelah konfirmasi `y/n` | R4 |
| `checkout()` | Menampilkan ringkasan pesanan, mengonfirmasi pembayaran (`y/n`), dan mengosongkan keranjang | R5 |
| `main()` | Menjalankan perulangan utama CLI, menampilkan daftar perintah berulang, dan meminta konfirmasi (`y/n`) saat perintah `exit` dijalankan | R1–R6 |