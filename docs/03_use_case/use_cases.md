# Use Cases: PecelBuSigit


## UC01: Lihat Menu
- **Actor:** User
- **Requirement:** R1, R6
- **Main steps:**
  1. Pengguna mengetik perintah `menu`
  2. Aplikasi membaca daftar menu yang telah dimuat dari file terpisah saat aplikasi dijalankan
  3. Aplikasi menampilkan nomor menu, nama menu, dan harganya
- **Wrong input:**
  - Data menu kosong atau file tidak ditemukan: aplikasi menampilkan `"Data menu tidak tersedia"`

## UC02: Tambah ke Keranjang
- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. Pengguna mengetik perintah `add`
  2. Aplikasi menampilkan arahan `"Masukkan nomor menu: "`
  3. Pengguna memasukkan nomor menu
  4. Aplikasi menampilkan arahan `"Masukkan jumlah: "`
  5. Pengguna memasukkan jumlah pesanan
  6. Aplikasi menambahkan item ke dalam keranjang dan menampilkan `"<jumlah>x <nama_menu> berhasil ditambahkan ke keranjang"`
- **Wrong input:**
  - Nomor menu bukan angka atau tidak ditemukan: aplikasi menampilkan `"Nomor menu tidak valid"`
  - Jumlah bukan angka atau kurang dari 1: aplikasi menampilkan `"Jumlah harus berupa angka minimal 1"`

## UC03: Lihat Keranjang
- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. Pengguna mengetik perintah `cart`
  2. Aplikasi menghitung subtotal tiap item dan total harga seluruh pesanan di keranjang
  3. Aplikasi menampilkan daftar item beserta jumlah, subtotal, dan total harganya
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`

## UC04: Kelola Keranjang
- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. Pengguna mengetik perintah `update`, `remove`, atau `clear`
  2. Jika memilih `update`, aplikasi menampilkan isi keranjang lalu menampilkan arahan `"Masukkan nomor item: "` dan `"Masukkan jumlah baru: "`
  3. Jika memilih `remove`, aplikasi menampilkan isi keranjang lalu menampilkan arahan `"Masukkan nomor item: "`
  4. Jika memilih `clear`, aplikasi menampilkan arahan `"Kosongkan keranjang? (y/n): "`
  5. Aplikasi memperbarui jumlah item, menghapus item, atau mengosongkan keranjang sesuai perintah dan menampilkan pesan konfirmasi
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang masih kosong"`
  - Nomor item bukan angka atau tidak ditemukan: aplikasi menampilkan `"Item tidak ditemukan di keranjang"`
  - Jumlah baru pada `update` bukan angka atau kurang dari 1: aplikasi menampilkan `"Jumlah harus berupa angka minimal 1"`
  - Input konfirmasi pada `clear` selain `y` atau `n`: aplikasi menampilkan `"Input tidak valid, masukkan y atau n"`

## UC05: Selesaikan Pesanan
- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. Pengguna mengetik perintah `checkout`
  2. Aplikasi menampilkan ringkasan isi keranjang dan total harga, lalu menampilkan arahan `"Konfirmasi checkout? (y/n): "`
  3. Pengguna memasukkan `y` untuk menyelesaikan pesanan (atau `n` untuk kembali ke menu utama)
  4. Aplikasi mengosongkan keranjang dan menampilkan `"Checkout berhasil, terima kasih telah memesan!"`
- **Wrong input:**
  - Keranjang masih kosong: aplikasi menampilkan `"Keranjang kosong, tidak dapat melakukan checkout"`
  - Input konfirmasi selain `y` atau `n`: aplikasi menampilkan `"Input tidak valid, masukkan y atau n"`