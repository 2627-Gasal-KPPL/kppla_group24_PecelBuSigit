# Testing: PecelBuSigit

## Test Cases (Run 1)
| ID | Req | Input | Output Diharapkan | Output Aktual | Hasil |
| --- | --- | --- | --- | --- | --- |
| T01 | R1, R6 | `menu` (kondisi normal) | Menampilkan daftar menu (1–13) beserta harga | `Data menu tidak tersedia` (file `data/menu.json` belum tersedia) | Fail |
| T02 | R6 | `menu` (file `data/menu.json` tidak ada) | `Data menu tidak tersedia` tanpa aplikasi crash | `Data menu tidak tersedia` | Pass |
| T03 | R2 | `add` -> menu `1`, jumlah `2` | `2x Nasi Pecel berhasil ditambahkan ke keranjang` | `Data menu tidak tersedia` | Fail |
| T04 | R2 | `add` -> menu `99` | `Nomor menu tidak valid` | Belum dapat diuji (terhalang T01) | Fail |
| T05 | R2 | `add` -> menu `1`, jumlah `0` / `abc` | `Jumlah harus berupa angka minimal 1` | Belum dapat diuji (terhalang T01) | Fail |
| T06 | R3 | `cart` (keranjang kosong) | `Keranjang masih kosong` | `Keranjang masih kosong` | Pass |
| T07 | R3 | `cart` (keranjang berisi item) | Menampilkan daftar item, jumlah, subtotal, dan total harga | Belum dapat diuji (terhalang T03) | Fail |
| T08 | R4 | `update` (keranjang kosong) | `Keranjang masih kosong` | `Keranjang masih kosong` | Pass |
| T09 | R4 | `update` -> item `1`, jumlah baru `3` | Jumlah item berhasil diperbarui menjadi 3 | Belum dapat diuji (terhalang T03) | Fail |
| T10 | R4 | `update` -> item `99` / jumlah `0` | Pesan error item tidak ditemukan / jumlah minimal 1 | Belum dapat diuji (terhalang T03) | Fail |
| T11 | R4 | `remove` (keranjang kosong) | `Keranjang masih kosong` | `Keranjang masih kosong` | Pass |
| T12 | R4 | `remove` -> item `1` | Item berhasil dihapus dari keranjang | Belum dapat diuji (terhalang T03) | Fail |
| T13 | R4 | `remove` -> item `99` / `abc` | `Item tidak ditemukan di keranjang` | Belum dapat diuji (terhalang T03) | Fail |
| T14 | R4 | `clear` (keranjang kosong) | `Keranjang masih kosong` | `Keranjang masih kosong` | Pass |
| T15 | R4 | `clear` -> `y` (keranjang terisi) | `Keranjang berhasil dikosongkan` | Belum dapat diuji (terhalang T03) | Fail |
| T16 | R4 | `clear` -> `x` (input salah) | `Input tidak valid, masukkan y atau n` | Belum dapat diuji (terhalang T03) | Fail |
| T17 | R5 | `checkout` (keranjang kosong) | `Keranjang kosong, tidak dapat melakukan checkout` | `Keranjang kosong, tidak dapat melakukan checkout` | Pass |
| T18 | R5 | `checkout` -> `y` (keranjang terisi) | `Checkout berhasil, terima kasih telah memesan!` dan keranjang kosong | Belum dapat diuji (terhalang T03) | Fail |
| T19 | R5 | `checkout` -> `z` (input salah) | `Input tidak valid, masukkan y atau n` | Belum dapat diuji (terhalang T03) | Fail |
| T20 | R1–R6 | `exit` -> `y` | `Terima kasih telah memesan di Pecel Bu Sigit!` dan aplikasi tertutup | `Terima kasih telah memesan di Pecel Bu Sigit!` dan aplikasi tertutup | Pass |

## Summary
20 test cases. 
Run 1: 7 pass, 13 fail (mayoritas skenario gagal/terhalang karena file `menu.json` berada di direktori yang salah, seharusnya berada di `data/`).