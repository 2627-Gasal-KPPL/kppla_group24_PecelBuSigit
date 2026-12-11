# Use Cases: PecelBuSigit

## UC01: Lihat Menu
- **Actor:** Customer
- **Requirement:** R1, R6
- **Main steps:**
  1. Customer mengetik perintah `menu`
  2. Aplikasi membaca daftar menu yang telah dimuat dari file terpisah saat aplikasi dijalankan
  3. Aplikasi menampilkan nomor menu, nama menu, dan harganya
- **Wrong input:**
  - Data menu kosong atau file tidak ditemukan: aplikasi menampilkan `"Data menu tidak tersedia"`

## UC02: Tambah ke Keranjang
- **Actor:** Customer
- **Requirement:** R2
- **Main steps:**
  1. Customer mengetik perintah `add`
  2. Aplikasi menampilkan arahan `"Masukkan nomor menu: "`
  3. Customer memasukkan nomor menu
  4. Aplikasi menampilkan arahan `"Masukkan jumlah: "`
  5. Customer memasukkan jumlah pesanan
  6. Aplikasi menambahkan item ke dalam keranjang dan menampilkan `"<jumlah>x <nama_menu> berhasil ditambahkan ke keranjang"`
- **Wrong input:**
  - Nomor menu bukan angka atau tidak ditemukan: aplikasi menampilkan `"Nomor menu tidak valid"`
  - Jumlah bukan angka atau kurang dari 1: aplikasi menampilkan `"Jumlah harus berupa angka minimal 1"`

## UC03: Lihat Keranjang
- **Actor:** Customer
- **Requirement:** R3
- **Main steps:**
  1. Customer mengetik perintah `cart`
  2. Aplikasi menghitung subtotal tiap item dan total harga seluruh pesanan di keranjang
  3. Aplikasi menampilkan daftar item beserta jumlah, subtotal, dan total harganya
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`

## UC04: Ubah Jumlah Item
- **Actor:** Customer
- **Requirement:** R4
- **Main steps:**
  1. Customer mengetik perintah `update`
  2. Aplikasi menampilkan isi keranjang lalu menampilkan arahan `"Masukkan nomor item: "`
  3. Customer memasukkan nomor item yang ingin diubah
  4. Aplikasi menampilkan arahan `"Masukkan jumlah baru: "`
  5. Customer memasukkan jumlah baru
  6. Aplikasi memperbarui jumlah item di keranjang dan menampilkan pesan konfirmasi
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`
  - Nomor item bukan angka atau tidak ditemukan: aplikasi menampilkan `"Item tidak ditemukan di keranjang"`
  - Jumlah baru bukan angka atau kurang dari 1: aplikasi menampilkan `"Jumlah harus berupa angka minimal 1"`

## UC05: Hapus Item
- **Actor:** Customer
- **Requirement:** R4
- **Main steps:**
  1. Customer mengetik perintah `remove`
  2. Aplikasi menampilkan isi keranjang lalu menampilkan arahan `"Masukkan nomor item: "`
  3. Customer memasukkan nomor item yang ingin dikurangi atau dihapus
  4. Aplikasi menampilkan arahan `"Masukkan jumlah yang ingin dihapus: "`
  5. Customer memasukkan jumlah yang ingin dihapus
  6. Aplikasi mengurangi jumlah item tersebut di keranjang (atau menghapus item sepenuhnya jika jumlah yang dihapus sama dengan jumlah pesanan saat ini) dan menampilkan pesan konfirmasi
- **Wrong input:**
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`
  - Nomor item bukan angka atau tidak ditemukan: aplikasi menampilkan `"Item tidak ditemukan di keranjang"`

## UC06: Kosongkan Keranjang
- **Actor:** Customer
- **Requirement:** R4
- **Main steps:**
  1. Customer mengetik perintah `clear`
  2. Aplikasi menampilkan arahan `"Kosongkan keranjang? (y/n): "`
  3. Customer memasukkan `y` untuk mengonfirmasi (atau `n` untuk membatalkan)
  4. Aplikasi mengosongkan seluruh isi keranjang dan menampilkan pesan konfirmasi
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`
  - Input konfirmasi selain `y` atau `n`: aplikasi menampilkan `"Input tidak valid, masukkan y atau n"`

## UC07: Selesaikan Pesanan
- **Actor:** Customer
- **Requirement:** R5
- **Main steps:**
  1. Customer mengetik perintah `checkout`
  2. Aplikasi menampilkan ringkasan isi keranjang dan total harga, lalu menampilkan arahan `"Konfirmasi checkout? (y/n): "`
  3. Customer memasukkan `y` untuk menyelesaikan pesanan (atau `n` untuk kembali ke menu utama)
  4. Aplikasi mengosongkan keranjang dan menampilkan `"Checkout berhasil, terima kasih telah memesan!"`
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang kosong, tidak dapat melakukan checkout"`
  - Input konfirmasi selain `y` atau `n`: aplikasi menampilkan `"Input tidak valid, masukkan y atau n"`
