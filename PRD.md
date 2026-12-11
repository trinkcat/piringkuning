# **PRODUCT REQUIREMENTS DOCUMENT (PRD) – PringKu**

## **1\. Ringkasan Produk**

### **1.1 Deskripsi Produk**

PringKu merupakan aplikasi berbasis web yang menghubungkan mahasiswa Universitas Indonesia dengan mitra kantin yang menawarkan makanan surplus atau makanan yang masih tersedia untuk dijual. Aplikasi membantu mahasiswa menemukan makanan dengan harga terjangkau, melakukan pemesanan, memilih waktu pengambilan, serta memantau status pesanan. Di sisi lain, mitra kantin dapat menambahkan makanan, mengelola ketersediaan, menerima pesanan, memperbarui status pesanan, dan melihat ringkasan penjualan.

PringKu mengusung konsep **hemat uang, selamatkan makanan** dengan menyediakan informasi makanan dan ketersediaan stok dari berbagai kantin di lingkungan Universitas Indonesia.

### **1.2 Latar Belakang**

Makanan yang tidak terjual di kantin berpotensi menjadi limbah, sementara mahasiswa membutuhkan pilihan makanan yang praktis dan sesuai anggaran. PringKu menyediakan sarana digital yang mempertemukan kedua kebutuhan tersebut melalui katalog makanan, keranjang pemesanan, informasi stok, dan pengelolaan pesanan.

### **1.3 Tujuan Produk**

1. Memudahkan mahasiswa menemukan makanan yang tersedia di kantin UI dengan harga terjangkau.
2. Memudahkan mahasiswa memesan satu atau beberapa pilihan makanan melalui keranjang.
3. Membantu mitra kantin memasarkan makanan dan mengelola pesanan.
4. Menyediakan informasi stok dan status makanan yang mudah dipahami.
5. Menampilkan ringkasan penjualan dan jumlah makanan yang berhasil dimanfaatkan.
6. Meningkatkan pemanfaatan makanan surplus yang masih layak dikonsumsi.

### **1.4 Identitas dan Tampilan Produk**

Antarmuka PringKu menggunakan:

- Warna dominan kuning muda dengan aksen oranye.
- Warna hijau sage sebagai warna pendukung.
- Latar belakang krem terang dan kartu berwarna putih/krem.
- Tipografi Onest.
- Ikon sederhana untuk navigasi, makanan, keranjang, notifikasi, laporan, dan status.
- Tata letak responsif untuk komputer dan perangkat seluler.

Spesifikasi rinci warna, tipografi, jarak, bentuk, ikon, komponen, dan perilaku responsif diuraikan pada **Bagian 12.4**. Setiap screenshot pada folder `screenshot/` dipetakan ke bagian PRD yang dirujuknya pada **Bagian 12.5**.

## **2\. Target Pengguna dan Hak Akses**

### **2.1 Mahasiswa**

mahasiswa Universitas Indonesia yang menggunakan PringKu untuk:

- Melihat makanan yang tersedia.
- Mencari makanan berdasarkan nama atau kantin.
- Menyaring dan mengurutkan daftar makanan.
- Melihat detail makanan dan stok.
- Menambahkan makanan ke keranjang.
- Mengubah jumlah makanan dalam keranjang.
- Memilih waktu pengambilan dan metode pembayaran.
- Melakukan checkout.
- Melihat status dan detail pesanan.
- Membatalkan pesanan sesuai ketentuan.
- Mengonfirmasi bahwa makanan telah diambil melalui tombol "Sudah Diambil" ketika pesanan berstatus Ready.
- Melihat notifikasi dan memperbarui profil.

### **2.2 Mitra Kantin**

Penjual atau pengelola kantin yang menggunakan PringKu untuk:

- Melihat ringkasan aktivitas kantin.
- Menambahkan makanan ke katalog.
- Melihat katalog makanan yang dikelola.
- Mencari makanan pada katalog mitra.
- Melihat pesanan yang masuk.
- Memperbarui status pesanan.
- Melihat notifikasi aktivitas.
- Melihat laporan penjualan, grafik, dan wawasan contoh.
- Memperbarui profil.

### **2.3 Pemilihan Peran**

Pada halaman awal terdapat dua pilihan:

- **Masuk sebagai Mahasiswa**
- **Masuk sebagai Mitra Kantin**

Pilihan tersebut menentukan jalur masuk dan tampilan aplikasi yang akan dibuka. Mahasiswa diarahkan ke metode SSO UI, sedangkan Mitra Kantin diarahkan ke metode Google pada rancangan antarmuka saat ini.

Dalam implementasi dengan autentikasi nyata, peran harus diverifikasi terhadap akun yang berhasil diautentikasi. Pengguna tidak boleh memperoleh hak akses Mitra Kantin hanya dengan memilih tombol peran apabila akun tersebut tidak terdaftar sebagai mitra.

### **2.4 Admin**

Admin bukan pengguna utama pada antarmuka saat ini. PRD ini tidak mensyaratkan dashboard Admin. Pengelolaan administratif platform berada di luar ruang lingkup antarmuka MVP.

## **3\. Ruang Lingkup Produk**

### **3.1 Fitur Umum**

1. Halaman awal.
2. Pemilihan jalur masuk Mahasiswa atau Mitra Kantin.
3. Masuk melalui SSO UI untuk Mahasiswa dan Google untuk Mitra Kantin sesuai rancangan saat ini.
4. Navigasi berbeda berdasarkan peran.
5. Ubah Profil.
6. Notifikasi.
7. Tampilan responsif komputer dan perangkat seluler.

### **3.2 Fitur Mahasiswa**

1. dasbor mahasiswa.
2. Kategori makanan: Semua, Makanan, Minuman, dan Camilan.
3. Katalog makanan tersedia.
4. Pencarian makanan/kantin.
5. Penyaringan jenis makanan, kantin, rentang harga, dan ketersediaan.
6. Pengurutan rekomendasi, harga rendah ke tinggi, harga tinggi ke rendah, dan nama A–Z.
7. Detail makanan melalui modal.
8. Penambahan makanan ke keranjang.
9. Pengelolaan isi keranjang.
10. Pemilihan waktu pengambilan.
11. Pemilihan metode pembayaran yang tersedia pada antarmuka.
12. Checkout.
13. Pesanan Saya dan detail pesanan.
14. Pembatalan pesanan sesuai status.
15. Konfirmasi pengambilan makanan.
16. Rekomendasi makanan dan karusel Rekomendasi Hari Ini.
17. Ringkasan dampak berupa jumlah porsi makanan yang diselamatkan dan estimasi pengurangan CO₂.

### **3.3 Fitur Mitra Kantin**

1. dasbor mitra kantin.
2. Ringkasan makanan aktif, pesanan baru, penjualan hari ini, dan makanan yang diselamatkan.
3. Tambah Makanan.
4. Menu/katalog makanan mitra.
5. Pencarian menu.
6. Pengelolaan status pesanan.
7. Penyaringan pesanan berdasarkan status.
8. Notifikasi aktivitas.
9. Laporan penjualan.
10. Grafik penjualan untuk periode 7 hari dan 30 hari.
11. Tampilan Wawasan AI sebagai konten contoh pada rancangan saat ini.

### **3.4 Di Luar Ruang Lingkup MVP**

1. Pemrosesan rekomendasi menggunakan model AI sungguhan.
2. Pemrosesan pembayaran digital melalui gerbang pembayaran.
3. Dasbor Admin khusus.
4. Integrasi layanan pengiriman makanan.
5. Pengantaran makanan ke lokasi mahasiswa.
6. Sistem prediksi stok atau permintaan yang benar-benar menggunakan machine learning.

## **4\. Konteks Penggunaan**

### **4.1 Lingkungan Penggunaan**

PringKu digunakan di lingkungan Universitas Indonesia dan mencakup berbagai lokasi kantin/tenant. Aplikasi dapat diakses melalui komputer maupun perangkat seluler dengan koneksi internet.

Daftar lokasi kantin yang ditampilkan pada penyaringan HTML pringku (11)(2).html:

- Kanmer (Merah)
- Kanjiw (Sejiwa)
- Takor (FISIP)
- Kansas (Sastra)
- KaFe (FEB)
- Kantek (Teknik)
- Kanvoks (Vokasi)
- Pusgiwa
- BaMen (FIA)
- Dallas (FMIPA)
- KanCil (Pacil)
- Kankes (FKM)
- KanToa (FKM)
- KanRIK
- Prima
- Asrama

Daftar tersebut harus disimpan sebagai data referensi agar dapat digunakan secara konsisten pada penyaringan dan formulir makanan.

### **4.2 Situasi Penggunaan**

Mahasiswa menggunakan aplikasi ketika ingin mencari makanan dengan harga terjangkau atau makanan yang masih tersedia di kantin. Mitra menggunakan aplikasi untuk menawarkan makanan, memperbarui ketersediaan, dan mengelola pesanan yang masuk.

### **4.3 Waktu Pengambilan**

Antarmuka menyediakan pilihan rentang waktu pengambilan:

- 10.00–12.00
- 12.00–14.00
- 14.00–16.00
- 16.00–18.00

Pilihan yang ditampilkan harus dapat disesuaikan dengan waktu operasional kantin. Sistem harus menyimpan pilihan waktu pengambilan pada setiap pesanan.

## **5\. Kebutuhan Fungsional**

### **5.1 Halaman Umum dan Autentikasi**

**FR-01 — Halaman Awal**

Sistem menampilkan halaman awal yang memuat:

- Logo PringKu.
- Judul "Selamat Datang di PringKu!".
- Deskripsi singkat bahwa PringKu menghubungkan makanan surplus kantin dengan mahasiswa.
- Slogan "Hemat uang, selamatkan makanan".
- Tombol "Masuk sebagai Mahasiswa".
- Tombol "Masuk sebagai Mitra Kantin".

> **Rujukan screenshot:** [`mahasiswa/landing page.png`](../screenshot/mahasiswa/landing%20page.png) dan [`mitra kantin/landing page.png`](../screenshot/mitra%20kantin/landing%20page.png) menampilkan logo, judul "Selamat Datang di PringKu!", deskripsi, serta tombol "Masuk sebagai Mahasiswa" (oranye) dan "Masuk sebagai Mitra Kantin" (putih). Rancangan visual: Bagian 12.1 butir 1.

**FR-02 — Pemilihan Jalur Masuk**

Ketika Mahasiswa memilih tombol masuk sebagai Mahasiswa, sistem menampilkan halaman login dengan pilihan SSO UI. Ketika Mitra Kantin memilih tombol masuk sebagai Mitra Kantin, sistem menampilkan halaman login dengan pilihan Google. Pilihan jalur masuk menentukan halaman dan hak akses yang dituju setelah autentikasi.

> **Rujukan screenshot:** [`mahasiswa/log in dengan sso.png`](../screenshot/mahasiswa/log%20in%20dengan%20sso.png) (jalur Mahasiswa, tombol "Login dengan SSO UI") dan [`mitra kantin/log in dengan google.png`](../screenshot/mitra%20kantin/log%20in%20dengan%20google.png) (jalur Mitra Kantin, tombol "Login dengan Google"). Keduanya menampilkan peran terpilih pada kartu login.

**FR-03 — Autentikasi Mahasiswa melalui SSO UI**

Sistem menyediakan tombol "Masuk dengan SSO UI". Pada implementasi sebenarnya, tombol mengarahkan pengguna ke layanan autentikasi SSO UI. Setelah autentikasi berhasil, sistem menerima identitas pengguna dan memeriksa hak aksesnya sebelum menampilkan dasbor mahasiswa.

> **Rujukan screenshot:** [`mahasiswa/log in dengan sso.png`](../screenshot/mahasiswa/log%20in%20dengan%20sso.png).

**FR-04 — Autentikasi Mitra Kantin melalui Google**

Sistem menyediakan tombol "Masuk dengan Google". Pada implementasi sebenarnya, tombol mengarahkan pengguna ke proses autentikasi Google. Setelah autentikasi berhasil, sistem memeriksa apakah akun memiliki hak akses Mitra Kantin sebelum menampilkan dasbor mitra kantin.

> **Rujukan screenshot:** [`mitra kantin/log in dengan google.png`](../screenshot/mitra%20kantin/log%20in%20dengan%20google.png).

**FR-05 — Hak Akses Berdasarkan Peran**

Sistem membatasi akses berdasarkan peran akun:

- Mahasiswa mengakses Beranda, Jelajahi, Pesanan, Keranjang, Notifikasi, dan Ubah Profil.
- Mitra Kantin mengakses Beranda, Tambah Makanan, Pesanan, Menu, Laporan, dan Ubah Profil.
- Mitra tidak boleh mengubah atau melihat data pesanan dan makanan milik mitra lain.

> **Rujukan screenshot:** Perbedaan menu per peran terlihat pada bilah sisi [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) (Beranda, Jelajahi, Pesanan, Keranjang, Notifikasi) dan [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) (Beranda, Tambah Makanan, Pesanan, Menu, Laporan).

**FR-06 — Ubah Profil**

Sistem menyediakan halaman Ubah Profil yang memuat:

- Pratinjau foto profil.
- Nama lengkap.
- Nomor telepon.
- Tombol unggah/ubah foto.
- Tombol hapus foto (berwarna abu-abu dan tidak dapat ditekan selama belum ada foto profil).
- Tombol Batal.
- Tombol Simpan Perubahan.

Nama lengkap dan nomor telepon wajib diisi. Nomor telepon divalidasi sebagai 8–15 digit, dengan kemungkinan awalan tanda + dan pemisah spasi atau tanda hubung. Foto profil menerima JPG atau PNG. Sistem menampilkan pratinjau sebelum perubahan disimpan.

> **Rujukan screenshot:** [`mahasiswa/profil.png`](../screenshot/mahasiswa/profil.png) dan [`mitra kantin/profil.png`](../screenshot/mitra%20kantin/profil.png). Pada kedua screenshot tombol "Hapus Foto" berwarna abu-abu dan tidak dapat ditekan karena belum ada foto; tanda bintang merah menandai kolom wajib (Nama Lengkap, Nomor Telepon).

**FR-07 — Navigasi Berdasarkan Peran**

Sistem menyediakan bilah sisi pada komputer dan navigasi bawah pada perangkat seluler. Menu Mahasiswa dan Mitra Kantin harus berbeda sesuai daftar hak akses pada FR-05. Menu aktif diberi penanda visual.

> **Rujukan screenshot:** Bilah sisi komputer: [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) dan [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) (menu aktif berlatar kuning, kotak "Hemat Makanan" di bagian bawah). Navigasi bawah perangkat seluler dijelaskan pada Bagian 12.4.6 dan 12.4.7; belum ada screenshot tampilan seluler pada folder screenshot.

**FR-08 — Pencarian pada bilah atas**

bilah atas menyediakan kolom pencarian pada halaman Beranda Mahasiswa, Beranda Mitra, dan Jelajahi. Pada halaman Jelajahi, kata kunci digunakan untuk mencocokkan nama makanan atau nama kantin. Pencarian harus dapat dikosongkan ketika pengguna berpindah ke halaman lain.

> **Rujukan screenshot:** [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png) (kolom pencarian berisi kata kunci "ayam"), serta kolom pencarian pada [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png), [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png), dan [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png).

### **5.2 Fitur Mahasiswa**

**FR-09 — Dasbor Mahasiswa**

Dasbor mahasiswa memuat:

- Sapaan dan deskripsi singkat PringKu.
- Visual/ilustrasi makanan.
- Tab kategori Semua, Makanan, Minuman, dan Camilan.
- Bagian Makanan Tersedia.
- Tombol Lihat Semua.
- Komponen Asisten AI/Rekomendasi Pintar.
- Karusel Rekomendasi Hari Ini dengan tombol sebelumnya dan berikutnya.
- Ringkasan jumlah makanan tersedia.
- Ringkasan jumlah pesanan Mahasiswa.
- Ringkasan dampak global pada bilah sisi, yaitu jumlah porsi makanan diselamatkan dan estimasi CO₂.

> **Rujukan screenshot:** [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png): sapaan "Halo, PringKu!", ilustrasi makanan (placeholder), tab kategori, Makanan Tersedia dengan tautan "Lihat Semua", kartu Asisten AI "Rekomendasi Pintar", karusel "Rekomendasi Hari Ini", dan ringkasan dampak pada bilah sisi.

**FR-10 — Kategori Makanan**

Sistem menyediakan kategori:

- Semua.
- Makanan.
- Minuman.
- Camilan.

Ketika kategori dipilih, daftar makanan pada dashboard diperbarui sesuai kategori tersebut.

> **Rujukan screenshot:** [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) (tab Semua, Makanan, Minuman, Camilan; tab aktif berwarna oranye).

**FR-11 — Kartu Makanan**

Setiap kartu makanan menampilkan:

- Foto makanan atau gambar sementara.
- Nama makanan.
- Harga.
- Nama/lokasi kantin.
- Status ketersediaan.
- Jumlah porsi yang tersedia.
- Tombol/ikon untuk menambahkan makanan ke keranjang.

Kartu makanan yang stoknya habis tidak dapat dipesan.

> **Rujukan screenshot:** Kartu makanan terlihat pada [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) dan [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png): foto/placeholder di atas, nama, harga, ikon lokasi dengan nama kantin, badge ketersediaan beserta jumlah porsi, dan tombol keranjang bulat hijau di pojok kanan atas foto.

**FR-12 — Jelajahi Makanan**

Sistem menyediakan halaman Jelajahi yang menampilkan katalog makanan dan jumlah hasil yang ditemukan. Halaman ini memiliki penyaringan dan pengurutan serta dapat menampilkan pesan ketika tidak ada makanan yang sesuai.

> **Rujukan screenshot:** [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png) ("Menampilkan 4 makanan") dan [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png) ("Menampilkan 12 makanan").

**FR-13 — Pencarian Makanan**

Sistem memungkinkan Mahasiswa mencari makanan berdasarkan kata kunci nama makanan atau nama kantin. Hasil pencarian diperbarui berdasarkan kata kunci yang dimasukkan.

> **Rujukan screenshot:** [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png).

**FR-14 — Penyaringan Makanan**

Sistem menyediakan penyaringan berikut:

1. Jenis makanan: Semua, Makanan Berat, Minuman, Camilan.
2. Kantin: Semua Kantin dan daftar lokasi kantin pada Bagian 4.1.
3. Rentang harga:
   - Di bawah Rp5.000.
   - Rp5.000 sampai di bawah Rp10.000.
   - Rp10.000 sampai Rp20.000.
   - Di atas Rp20.000.
4. Ketersediaan:
   - Semua.
   - Tersedia.
   - Stok Terbatas.
   - Habis.

Batas rentang harga tidak boleh tumpang tindih. Status stok ditentukan sebagai berikut:

- Habis: stok 0.
- Stok Terbatas: stok 1–5 porsi.
- Tersedia: stok lebih dari 5 porsi.

> **Rujukan screenshot:** Jenis makanan: [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png). Kantin: [`mahasiswa/filter kantin.png`](../screenshot/mahasiswa/filter%20kantin.png) (16 lokasi pada Bagian 4.1). Rentang harga: [`mahasiswa/filter rentnag harga.png`](../screenshot/mahasiswa/filter%20rentnag%20harga.png). Ketersediaan: [`mahasiswa/filter ketersediaan.png`](../screenshot/mahasiswa/filter%20ketersediaan.png).

**FR-15 — Pengurutan Makanan**

Sistem menyediakan pilihan pengurutan:

- Rekomendasi.
- Harga rendah ke tinggi.
- Harga tinggi ke rendah.
- Nama A–Z.

Pilihan Rekomendasi menggunakan urutan sederhana yang dapat ditentukan dari ketersediaan atau popularitas data aplikasi. Pada MVP, fitur ini tidak menggunakan model AI.

> **Rujukan screenshot:** [`mahasiswa/filter rekomendasi.png`](../screenshot/mahasiswa/filter%20rekomendasi.png) (pilihan Urutkan: Rekomendasi, Harga: Rendah - Tinggi, Harga: Tinggi - Rendah, Nama: A - Z).

**FR-16 — Detail Makanan dan Modal Pemesanan**

Ketika kartu makanan dipilih, sistem menampilkan modal yang berisi:

- Foto makanan.
- Nama makanan.
- Nama kantin.
- Harga satuan.
- Stok tersedia.
- Kontrol jumlah pesanan dengan tombol minus dan plus.
- Pilihan waktu pengambilan.
- Pilihan metode pembayaran.
- Total harga berdasarkan jumlah yang dipilih.
- Tombol Keranjang.
- Tombol Pesan Sekarang.

Jumlah pesanan minimal 1 dan tidak boleh melebihi stok tersedia. Total harga dihitung ulang setiap kali jumlah pesanan berubah.

> **Rujukan screenshot:** Belum ada screenshot khusus modal detail makanan. Modal mengikuti pola visual modal pada [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) (kartu putih, sudut membulat 16 px, tombol di bagian bawah) dan spesifikasi pada Bagian 12.4.6. Disarankan menambahkan screenshot modal ini pada folder `mahasiswa/`.

**FR-17 — Keranjang**

Sistem menyediakan halaman Keranjang yang dapat diakses melalui navigasi Mahasiswa. Keranjang memuat:

- Daftar makanan yang ditambahkan.
- Foto, nama makanan, nama kantin, dan harga satuan.
- Jumlah setiap makanan.
- Subtotal setiap item.
- Tombol tambah/kurangi jumlah.
- Tombol hapus item.
- Jumlah total porsi/item.
- Subtotal keseluruhan.
- Pilihan waktu pengambilan.
- Pilihan metode pembayaran.
- Total pembayaran.
- Tombol Checkout.
- Tombol Kosongkan Keranjang.

Jika keranjang kosong, sistem menampilkan pesan dan tombol Jelajahi Makanan.

> **Rujukan screenshot:** [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png): daftar item dengan foto, kontrol jumlah, tombol Hapus, panel Ringkasan Pesanan (jumlah item, subtotal, waktu pengambilan, metode pembayaran, total), tombol Checkout, dan Kosongkan Keranjang.

**FR-18 — Penambahan ke Keranjang**

Mahasiswa dapat menambahkan makanan ke keranjang melalui ikon keranjang pada kartu atau tombol Keranjang pada modal detail. Sistem memeriksa stok dan mencegah jumlah dalam keranjang melebihi stok yang tersedia. Badge keranjang menampilkan jumlah porsi dalam keranjang.

> **Rujukan screenshot:** Badge merah pada menu Keranjang di [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png); ikon keranjang pada kartu makanan di [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png).

**FR-19 — Checkout**

Sistem memvalidasi ulang ketersediaan dan jumlah stok seluruh item sebelum checkout. Jika stok salah satu item tidak lagi mencukupi, checkout dihentikan dan Mahasiswa diminta memeriksa kembali keranjang.

Mahasiswa memilih satu waktu pengambilan dan satu metode pembayaran untuk proses checkout. Jika metode QRIS dipilih, pesanan baru dibuat setelah simulasi pembayaran diselesaikan. Jika metode Tunai dipilih, pesanan dibuat setelah checkout dikonfirmasi. Setelah proses berhasil, item keranjang diubah menjadi pesanan dan keranjang dikosongkan.

Sesuai pola JavaScript pada HTML pringku (11)(2).html saat ini, setiap item makanan dalam keranjang dibuat sebagai satu pesanan tersendiri. Satu kali checkout dapat menghasilkan beberapa nomor pesanan apabila terdapat beberapa item makanan. Setiap pesanan menyimpan satu makanan, jumlah porsi, kantin, waktu pengambilan, metode pembayaran, dan total harga item tersebut.

> **Rujukan screenshot:** [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png) (tombol Checkout) dan [`mahasiswa/pembayaran.png`](../screenshot/mahasiswa/pembayaran.png) (kelanjutan alur ketika memilih QRIS).

**FR-20 — Metode Pembayaran**

Modal pemesanan dan halaman Keranjang menampilkan dua pilihan metode pembayaran: QRIS dan Tunai (Cash). Mahasiswa wajib memilih salah satu metode.

Jika Mahasiswa memilih QRIS, sistem menampilkan modal **Pembayaran QRIS** yang berisi kode QR contoh, total pembayaran, penghitung waktu 3 menit, tombol **Batalkan**, dan tombol **Selesaikan Pembayaran**. Kode QR merupakan ilustrasi acak untuk simulasi dan tidak dapat digunakan untuk transaksi sungguhan. Jika waktu habis, tombol penyelesaian disembunyikan dan tombol **Buat QRIS Baru** ditampilkan. Jika Mahasiswa menyelesaikan simulasi sebelum waktu habis, sistem membuat pesanan dan mencatat pembayaran QRIS sebagai sudah dibayar. Jika Mahasiswa membatalkan modal, pesanan tidak dibuat.

Jika Mahasiswa memilih Tunai, sistem langsung melanjutkan pembuatan pesanan dengan status pembayaran belum dibayar. Mahasiswa membayar langsung kepada Mitra Kantin saat pengambilan. Mitra dapat menekan tombol **Tandai Sudah Dibayar** setelah menerima uang tunai. Integrasi QRIS sungguhan dan payment gateway tidak termasuk dalam MVP.

> **Rujukan screenshot:** Pilihan QRIS/Tunai: [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png). Modal Pembayaran QRIS dengan kode QR contoh, penghitung waktu, total, tombol Batalkan dan Selesaikan Pembayaran: [`mahasiswa/pembayaran.png`](../screenshot/mahasiswa/pembayaran.png). Konfirmasi tunai oleh mitra (tombol "Tandai Sudah Dibayar"): [`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png).

**FR-21 — Waktu Pengambilan**

Mahasiswa memilih salah satu slot waktu pengambilan yang tersedia. Pilihan waktu yang sama ditampilkan pada modal pemesanan dan halaman Keranjang. Sistem menyimpan slot yang dipilih pada setiap pesanan.

> **Rujukan screenshot:** [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png) (pilihan waktu pengambilan 10:00 - 12:00 dan seterusnya).

**FR-22 — Pesanan Saya**

Halaman Pesanan Saya menampilkan daftar pesanan Mahasiswa. Setiap kartu pesanan menampilkan:

- Nama makanan dan jumlah porsi.
- Nama kantin.
- Waktu pengambilan.
- Status ringkas.
- Nomor pesanan.
- Tombol Lihat Detail.

Penyaringan Mahasiswa terdiri atas:

- Semua Pesanan.
- Untuk Diambil.
- Selesai.
- Dibatalkan.

Penyaringan Untuk Diambil mencakup pesanan dengan status Waiting, Confirmed, Preparing, dan Ready.

> **Rujukan screenshot:** [`mahasiswa/pesanan.png`](../screenshot/mahasiswa/pesanan.png): tab Semua Pesanan, Untuk Diambil, Selesai, Dibatalkan; kartu pesanan berisi nama makanan, kantin, waktu ambil, badge status, nomor pesanan, dan tombol "Lihat Detail".

**FR-23 — Detail Pesanan Mahasiswa**

Modal detail pesanan menampilkan:

- Nomor pesanan.
- Nama kantin.
- Waktu pengambilan.
- Metode pembayaran.
- Status pesanan.
- Total harga.

Jika status pesanan Waiting atau Confirmed, sistem menampilkan tombol Batalkan Pesanan. Jika status Ready, sistem menampilkan tombol Sudah Diambil. Untuk status lainnya, sistem hanya menampilkan tombol Tutup.

> **Rujukan screenshot:** [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) (status Menunggu Konfirmasi: tombol Batalkan Pesanan dan Tutup) dan [`mahasiswa/keterangan pesanan selesia.png`](../screenshot/mahasiswa/keterangan%20pesanan%20selesia.png) (status Selesai: hanya tombol Tutup).

**FR-24 — Pembatalan Pesanan Mahasiswa**

Mahasiswa dapat membatalkan pesanan selama statusnya Waiting atau Confirmed sesuai perilaku pada HTML pringku (11)(2).html. Setelah dibatalkan:

- Status berubah menjadi Cancelled.
- Stok makanan dikembalikan sesuai jumlah pesanan.
- Pesanan tidak lagi masuk ke kelompok Untuk Diambil.
- Data pembatalan tercatat.

Pembatalan tidak tersedia ketika status sudah Preparing, Ready, atau Completed.

> **Rujukan screenshot:** [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) (tombol "Batalkan Pesanan"). Hasil pembatalan terlihat pada sisi mitra di [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png).

**FR-25 — Konfirmasi Pengambilan**

Ketika status pesanan Ready, Mahasiswa dapat memilih tombol Sudah Diambil. Sistem mengubah status pesanan menjadi Completed. Aksi ini menjadi konfirmasi bahwa makanan telah diterima Mahasiswa.

> **Rujukan screenshot:** Belum ada screenshot modal dengan tombol "Sudah Diambil". Status Ready dari sisi mitra ditunjukkan pada [`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png); pola modal mengikuti [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png).

**FR-26 — Notifikasi Mahasiswa**

Sistem menyediakan halaman Notifikasi untuk Mahasiswa. Jenis notifikasi yang ditampilkan pada rancangan meliputi:

- Pesanan dikonfirmasi.
- Pesanan siap diambil.
- Informasi promo.

Notifikasi harus terkait dengan aktivitas atau informasi yang relevan bagi Mahasiswa. Konten promo dapat bersifat opsional dan hanya ditampilkan apabila data promo tersedia.

> **Rujukan screenshot:** [`mahasiswa/notifikasi.png`](../screenshot/mahasiswa/notifikasi.png) (Pesanan Dikonfirmasi, Pesanan Siap Diambil, Promo Hari Ini).

**FR-27 — Rekomendasi Pintar**

Dasbor menampilkan komponen Asisten AI/Rekomendasi Pintar. Pada implementasi awal, rekomendasi merupakan rekomendasi sederhana, bukan pemrosesan AI. Konten rekomendasi dapat menggunakan menu terpopuler dan ketersediaan makanan. Jika pengguna sudah memiliki riwayat pencarian atau pesanan, sistem dapat menampilkan teks rekomendasi yang merujuk pada riwayat tersebut.

> **Rujukan screenshot:** [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) (kartu "Rekomendasi Pintar" dengan label "Asisten AI").

**FR-28 — Rekomendasi Hari Ini**

Dasbor menampilkan karusel Rekomendasi Hari Ini. Mahasiswa dapat berpindah antar makanan menggunakan tombol sebelumnya dan berikutnya. Memilih item karusel membuka modal detail makanan yang sama seperti ketika kartu makanan dipilih.

> **Rujukan screenshot:** [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) (kartu "Rekomendasi Hari Ini" dengan tombol panah kiri dan kanan).

**FR-29 — Ringkasan Dampak**

Antarmuka menampilkan:

- Jumlah porsi makanan yang berhasil diselamatkan.
- Estimasi pengurangan CO₂.

Nilai dampak harus dihitung dari data transaksi yang memenuhi kriteria keberhasilan pemanfaatan makanan. Angka contoh pada HTML hanya data dummy. Rumus konversi porsi ke estimasi CO₂ harus ditetapkan dan didokumentasikan sebelum digunakan sebagai klaim dampak aktual.

> **Rujukan screenshot:** Ringkasan dampak "Hemat Makanan" (porsi diselamatkan dan Emisi CO₂ berkurang) di bagian bawah bilah sisi pada hampir seluruh screenshot, misalnya [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) dan [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png).

### **5.3 Fitur Mitra Kantin**

**FR-30 — Dasbor Mitra Kantin**

Dasbor mitra kantin memuat:

- Sapaan untuk mitra.
- Deskripsi singkat PringKu.
- Total Makanan Aktif.
- Pesanan Baru hari ini.
- Total Penjualan Hari Ini.
- Makanan Diselamatkan dalam satuan porsi.
- Bagian Makanan Tersedia.
- Tombol Tambah Baru.
- Panel Notifikasi.
- Bagian Pesanan Terbaru.

> **Rujukan screenshot:** [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png).

**FR-31 — Ringkasan Makanan Aktif**

Sistem menghitung jumlah menu mitra yang memiliki stok lebih dari 0. Makanan dengan stok 0 tidak dihitung sebagai makanan aktif tersedia.

> **Rujukan screenshot:** [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) (kartu "Total Makanan Aktif").

**FR-32 — Ringkasan Pesanan Baru**

Sistem menampilkan jumlah pesanan baru berdasarkan pesanan yang berstatus Waiting pada hari berjalan.

> **Rujukan screenshot:** [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) (kartu "Pesanan Baru").

**FR-33 — Ringkasan Penjualan dan Makanan Diselamatkan**

Dasbor menampilkan total penjualan hari ini dan jumlah porsi makanan yang berhasil dimanfaatkan. Nilai harus berasal dari data pesanan yang memenuhi kriteria perhitungan laporan, bukan angka statis.

> **Rujukan screenshot:** [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) (kartu "Total Penjualan Hari Ini" dan "Makanan Diselamatkan").

**FR-34 — Tambah Makanan**

Halaman Tambah Makanan memuat formulir:

- Foto Makanan.
- Unggah Foto.
- Hapus Foto (abu-abu dan tidak dapat ditekan selama belum ada foto).
- Pilih Kantin.
- Nama Makanan.
- Porsi Tersedia.
- Harga (Rp).
- Kategori: Makanan, Minuman, Camilan.
- Tombol Simpan.

Foto makanan dapat diunggah dari perangkat pengguna. Nama makanan, jumlah porsi, harga, dan kategori wajib diisi. Jumlah porsi harus bilangan bulat tidak negatif; harga harus bilangan bulat positif. Foto disimpan sebagai berkas atau lokasi penyimpanan yang dapat diakses aplikasi, bukan sebagai teks base64 permanen di tabel basis data.

> **Rujukan screenshot:** [`mitra kantin/tambah makanan.png`](../screenshot/mitra%20kantin/tambah%20makanan.png): kotak foto, tombol Unggah Foto dan Hapus Foto (abu-abu saat belum ada foto), Pilih Kantin, Nama Makanan, Porsi Tersedia, Harga (Rp), Kategori, dan tombol Simpan.

**FR-35 — Katalog Menu Mitra**

Halaman Menu menampilkan katalog makanan yang dikelola oleh Mitra Kantin. Setiap kartu menampilkan foto, nama, harga, kantin, dan status stok. Halaman menyediakan kolom pencarian berdasarkan nama makanan.

> **Rujukan screenshot:** [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png) (kolom pencarian dan kartu makanan dengan badge stok).

**FR-36 — Pengelolaan Menu dan Stok**

Mitra dapat melihat menu yang telah ditambahkan. Sistem harus menyediakan cara bagi mitra untuk memperbarui stok agar informasi ketersediaan sesuai dengan kondisi aktual. HTML pringku (11)(2).html menampilkan halaman Menu dan pencarian, tetapi belum menampilkan kontrol Edit/Hapus/Stok pada halaman tersebut. Kontrol tersebut perlu ditambahkan pada implementasi aplikasi agar data menu dapat dikelola setelah dibuat.

Perubahan stok harus memperbarui status ketersediaan:

- 0 porsi: Habis.
- 1–5 porsi: Stok Terbatas.
- Lebih dari 5 porsi: Tersedia.

> **Rujukan screenshot:** [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png): screenshot ini memperlihatkan bahwa kontrol Edit, Hapus, dan Stok memang belum ada, sehingga harus ditambahkan pada implementasi.

**FR-37 — Pengelolaan Pesanan Mitra**

Halaman Pesanan untuk Mitra (judul halaman "Detail Pesanan") menampilkan setiap pesanan masuk sebagai satu kartu. Setiap kartu memuat:

- Nama pembeli, nomor pesanan, dan waktu pengambilan.
- Nama makanan beserta jumlah porsi.
- Total harga.
- Indikator tahapan berupa empat segmen: Menunggu, Konfirmasi, Disiapkan, Siap. Segmen yang sudah dilalui berwarna hijau, segmen aktif berwarna oranye, dan segmen belum dilalui berwarna abu-abu muda.
- Kotak **Status Pesanan**: badge status, petunjuk satu kalimat tentang tindakan yang diharapkan, dan satu tombol langkah berikutnya.
- Kotak **Pembayaran**: badge metode dan status pembayaran, petunjuk tindakan, dan tombol "Tandai Sudah Dibayar" khusus pesanan Tunai yang belum dibayar.

Pada layar sempit (lebar 700 px atau kurang) kedua kotak tersebut disusun menjadi satu kolom. Pesanan berstatus Cancelled hanya menampilkan badge "Dibatalkan oleh pembeli" tanpa tombol tindakan.

> **Rujukan screenshot:** [`mitra kantin/tampilan pesanan.png`](../screenshot/mitra%20kantin/tampilan%20pesanan.png) (filter Semua) dan keenam screenshot kondisi status pada Bagian 12.5.

**FR-38 — Penyaringan Pesanan Mitra**

Sistem menyediakan penyaringan:

- Semua.
- Menunggu (Waiting).
- Dikonfirmasi (Confirmed).
- Disiapkan (Preparing).
- Siap (Ready).
- Selesai (Completed).
- Dibatalkan (Cancelled).

> **Rujukan screenshot:** Tab filter pada [`mitra kantin/tampilan pesanan.png`](../screenshot/mitra%20kantin/tampilan%20pesanan.png); tampilan hasil filter: [`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png), [`mitra kantin/pesanan - dikonfirmasi.png`](../screenshot/mitra%20kantin/pesanan%20-%20dikonfirmasi.png), [`mitra kantin/pesanan - disiapkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20disiapkan.png), [`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png), [`mitra kantin/pesanan - selesai.png`](../screenshot/mitra%20kantin/pesanan%20-%20selesai.png), [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png).

**FR-39 — Pembaruan Status Pesanan Mitra**

Mitra memperbarui status melalui satu tombol langkah berikutnya pada kotak Status Pesanan, dengan label sesuai status saat ini: Waiting → "Terima Pesanan", Confirmed → "Mulai Siapkan", Preparing → "Tandai Siap Diambil", Ready → "Selesaikan Pesanan". Tautan "Salah pencet? Kembali ke tahap sebelumnya" tersedia untuk mundur satu tahap pada status Confirmed, Preparing, dan Ready sebagai koreksi, dan tidak tersedia untuk status Completed dan Cancelled. Status yang tersedia adalah Waiting, Confirmed, Preparing, Ready, Completed, dan Cancelled. Sistem harus membatasi perubahan status sesuai alur yang valid dan mencatat waktu perubahan.

Alur normal:  
Waiting → Confirmed → Preparing → Ready → Completed.

Status Cancelled digunakan untuk pesanan yang dibatalkan sesuai ketentuan pembatalan. Mitra tidak boleh mengubah status Completed kembali ke status sebelumnya.

> **Rujukan screenshot:** Tombol langkah berikutnya per status: Terima Pesanan ([`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png)), Mulai Siapkan ([`mitra kantin/pesanan - dikonfirmasi.png`](../screenshot/mitra%20kantin/pesanan%20-%20dikonfirmasi.png)), Tandai Siap Diambil ([`mitra kantin/pesanan - disiapkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20disiapkan.png)), Selesaikan Pesanan ([`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png)); tanpa tombol pada [`mitra kantin/pesanan - selesai.png`](../screenshot/mitra%20kantin/pesanan%20-%20selesai.png) dan [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png).

**FR-40 — Notifikasi Mitra**

Dasbor dan halaman Notifikasi menampilkan pemberitahuan yang berkaitan dengan:

- Pesanan baru diterima.
- Pesanan siap diambil.
- Pengingat pengelolaan menu.
- Informasi stok atau wawasan.

Konten notifikasi harus bersumber dari aktivitas aplikasi. Contoh notifikasi statis pada HTML merupakan data dummy.

> **Rujukan screenshot:** [`mitra kantin/notifikasi.png`](../screenshot/mitra%20kantin/notifikasi.png) dan panel Notifikasi pada [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png).

**FR-41 — Laporan Penjualan**

Halaman Laporan Penjualan menampilkan ringkasan:

- Total Penjualan.
- Total Pesanan.
- Rata-rata per Pesanan.
- Makanan Diselamatkan.

Nilai laporan dihitung berdasarkan data transaksi dan periode yang dipilih. Penjualan dihitung dari pesanan Completed agar transaksi yang dibatalkan atau belum selesai tidak masuk ke pendapatan aktual.

> **Rujukan screenshot:** [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png) (empat kotak ringkasan: Total Penjualan, Total Pesanan, Rata-rata per Pesanan, Makanan Diselamatkan).

**FR-42 — Visualisasi Penjualan**

Sistem menampilkan grafik penjualan dengan pilihan periode:

- 7 Hari.
- 30 Hari.

Grafik menampilkan nilai penjualan per hari untuk periode 7 hari dan agregasi yang sesuai untuk periode 30 hari. Perubahan periode memperbarui grafik dan ringkasan yang relevan.

> **Rujukan screenshot:** [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png) (grafik batang "Visualisasi Penjualan" dengan pemilih periode "7 Hari").

**FR-43 — Wawasan Berbasis AI**

Halaman laporan menampilkan bagian Wawasan AI yang berisi contoh:

- Menu terlaris minggu ini.
- Saran jumlah porsi untuk hari berikutnya.
- Rata-rata waktu tunggu.
- Saran promosi atau pengelolaan stok.

Pada MVP, bagian ini merupakan tampilan wawasan contoh atau aturan sederhana berdasarkan data yang tersedia. Sistem tidak boleh mengklaim telah menjalankan model AI jika pemrosesan AI belum diimplementasikan. Nilai dan saran dummy harus diberi penanda sebagai contoh selama belum dihitung dari data nyata.

> **Rujukan screenshot:** [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png) (kartu "Wawasan AI" - "Pelacak Laporan Penjualan": Terlaris minggu ini dan Rata-rata waktu tunggu, masing-masing dengan saran). Screenshot belum memperlihatkan label "contoh" yang disyaratkan pada FR ini.

## **6\. Aturan Bisnis**

### **6.1 Akun dan Hak Akses**

1. Pengguna masuk melalui jalur Mahasiswa atau Mitra Kantin.
2. Hak akses harus diverifikasi berdasarkan identitas akun setelah autentikasi.
3. Mahasiswa hanya dapat melihat dan mengelola pesanan miliknya sendiri.
4. Mitra hanya dapat mengelola makanan, pesanan, dan laporan yang terkait dengan kantinnya.
5. Pengguna yang belum berhasil diautentikasi tidak dapat mengakses halaman internal aplikasi.

### **6.2 Makanan dan Ketersediaan**

1. Setiap makanan memiliki nama, foto opsional, kantin, harga, kategori, dan jumlah porsi.
2. Stok harus berupa bilangan bulat dan tidak boleh negatif.
3. Stok 0 berarti makanan Habis dan tidak dapat ditambahkan ke keranjang.
4. Stok 1–5 berarti Stok Terbatas.
5. Stok lebih dari 5 berarti Tersedia.
6. Mitra bertanggung jawab memperbarui stok sesuai kondisi persediaan sebenarnya.
7. Status ketersediaan diturunkan dari jumlah stok agar tidak terjadi perbedaan antara nilai stok dan label status.

### **6.3 Keranjang dan Pemesanan**

1. Mahasiswa dapat menambahkan satu atau beberapa makanan ke keranjang.
2. Jumlah setiap makanan dalam keranjang minimal 1 dan tidak boleh melebihi stok yang tersedia.
3. Mahasiswa dapat mengubah jumlah atau menghapus makanan sebelum checkout.
4. Sistem memvalidasi ulang seluruh stok saat checkout.
5. Jika stok salah satu item tidak mencukupi, checkout tidak diproses sampai keranjang diperbarui.
6. Mahasiswa memilih waktu pengambilan dan metode pembayaran sebelum checkout.
7. Sesuai perilaku HTML pringku (11)(2).html, setiap item makanan dalam keranjang menghasilkan satu pesanan tersendiri.
8. Total harga pesanan dihitung dari harga satuan dikalikan jumlah porsi.
9. Nomor pesanan menggunakan format yang mudah dibaca, misalnya TRX-0001.
10. Setelah checkout berhasil, keranjang dikosongkan.

### **6.4 Stok Setelah Pemesanan dan Pembatalan**

1. Pada perilaku HTML pringku (11)(2).html, stok dikurangi ketika checkout berhasil membuat pesanan.
2. Jika pesanan dibatalkan ketika statusnya Waiting atau Confirmed, stok dikembalikan sesuai jumlah pesanan.
3. Pengurangan dan pengembalian stok harus dilakukan secara konsisten dalam satu transaksi basis data.
4. Sistem tidak boleh menghasilkan stok negatif.
5. Checkout harus memvalidasi stok dan mengurangi stok dalam satu transaksi basis data agar dua checkout bersamaan tidak menggunakan stok yang sama.

### **6.5 Status Pesanan**

1. Pesanan baru berstatus Waiting.
2. Mitra dapat memperbarui status menjadi Confirmed, Preparing, dan Ready.
3. Mahasiswa dapat melihat kelompok Untuk Diambil yang mencakup Waiting, Confirmed, Preparing, dan Ready.
4. Mahasiswa dapat membatalkan pesanan ketika status Waiting atau Confirmed.
5. Mahasiswa dapat menandai pesanan Ready sebagai Sudah Diambil; status berubah menjadi Completed.
6. Mitra juga dapat memperbarui status pesanan menjadi Completed melalui kontrol status.
7. Pesanan Completed tidak dapat dibatalkan atau dikembalikan ke status sebelumnya.
8. Pesanan Cancelled tidak dapat diproses kembali.

### **6.6 Pembayaran**

1. Metode pembayaran yang tersedia adalah QRIS dan Tunai (Cash).
2. Mahasiswa wajib memilih salah satu metode pembayaran sebelum melanjutkan proses pemesanan.
3. Metode pembayaran dan status pembayarannya disimpan pada setiap pesanan.
4. Untuk metode QRIS, sistem menampilkan modal pembayaran berisi kode QR contoh, jumlah pembayaran, dan penghitung waktu selama 3 menit (180 detik).
5. Kode QR yang ditampilkan pada HTML merupakan kode ilustrasi untuk simulasi, bukan kode QRIS valid yang dapat dipindai untuk melakukan transaksi sungguhan.
6. Pada simulasi, Mahasiswa menekan tombol **Selesaikan Pembayaran** sebelum waktu habis untuk menyelesaikan alur pembayaran. Setelah tombol ditekan, sistem melanjutkan proses pembuatan pesanan dan mencatat pembayaran QRIS sebagai Sudah Dibayar.
7. Jika waktu pembayaran habis, sistem menampilkan kondisi pembayaran kedaluwarsa dan tombol **Buat QRIS Baru** untuk mengulang simulasi dengan penghitung waktu baru.
8. Jika Mahasiswa menekan **Batalkan** pada modal QRIS, proses pembayaran dibatalkan dan pesanan tidak dibuat.
9. Pembayaran QRIS pada MVP belum terhubung dengan payment gateway, penyedia QRIS, atau verifikasi transaksi sungguhan. Status Sudah Dibayar untuk QRIS hanya menunjukkan simulasi berhasil diselesaikan di dalam antarmuka.
10. Untuk metode Tunai, pesanan dibuat dengan status pembayaran Belum Dibayar. Mahasiswa membayar langsung kepada Mitra Kantin saat mengambil pesanan.
11. Mitra Kantin dapat menekan tombol **Tandai Sudah Dibayar** untuk mengonfirmasi bahwa uang tunai telah diterima. Setelah itu, status pembayaran berubah menjadi Sudah Dibayar.
12. Tombol konfirmasi pembayaran Tunai tidak lagi ditampilkan setelah status berubah menjadi Sudah Dibayar.
13. Status pembayaran dikelola secara terpisah dari status pesanan. Pesanan dapat mencapai status Completed meskipun pembayaran Tunai belum ditandai lunas; dalam kondisi tersebut sistem harus menampilkan peringatan kepada Mitra Kantin.

### **6.7 Pengambilan**

1. Mahasiswa memilih satu slot waktu pengambilan saat checkout.
2. Pengambilan dilakukan langsung di kantin yang tercantum pada pesanan.
3. Mahasiswa menandai pesanan sebagai Sudah Diambil ketika pesanan berstatus Ready.
4. Status Completed menunjukkan makanan telah diterima Mahasiswa.

### **6.8 Pelaporan**

1. Total penjualan dihitung dari pesanan Completed.
2. Total pesanan pada laporan harus menggunakan definisi periode yang konsisten dan dijelaskan pada antarmuka.
3. Rata-rata nilai pesanan dihitung dari total penjualan dibagi jumlah pesanan Completed pada periode yang sama.
4. Porsi makanan diselamatkan dihitung dari jumlah porsi pada pesanan Completed.
5. Estimasi CO₂ hanya ditampilkan sebagai estimasi apabila rumus konversinya telah ditetapkan.
6. Pesanan Waiting, Confirmed, Preparing, Ready, dan Cancelled tidak dihitung sebagai transaksi selesai.

## **7\. Status Pesanan dan Pembayaran**

### **7.1 Status Pesanan**

| **Status** | **Keterangan**                                                               |
| ---------- | ---------------------------------------------------------------------------- |
| Waiting    | Pesanan berhasil dibuat dan menunggu tindakan mitra kantin.                  |
| ---        | ---                                                                          |
| Confirmed  | Pesanan telah dikonfirmasi oleh mitra kantin.                                |
| ---        | ---                                                                          |
| Preparing  | Makanan sedang disiapkan oleh mitra kantin.                                  |
| ---        | ---                                                                          |
| Ready      | Makanan telah siap diambil oleh Mahasiswa.                                   |
| ---        | ---                                                                          |
| Completed  | Mahasiswa telah mengambil makanan atau mitra telah menandai pesanan selesai. |
| ---        | ---                                                                          |
| Cancelled  | Pesanan dibatalkan ketika masih memenuhi ketentuan pembatalan.               |
| ---        | ---                                                                          |

Rujukan visual setiap status pada sisi mitra: Waiting — [`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png); Confirmed — [`mitra kantin/pesanan - dikonfirmasi.png`](../screenshot/mitra%20kantin/pesanan%20-%20dikonfirmasi.png); Preparing — [`mitra kantin/pesanan - disiapkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20disiapkan.png); Ready — [`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png); Completed — [`mitra kantin/pesanan - selesai.png`](../screenshot/mitra%20kantin/pesanan%20-%20selesai.png); Cancelled — [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png). Pada sisi Mahasiswa, status Waiting tampak pada [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) dan Completed pada [`mahasiswa/keterangan pesanan selesia.png`](../screenshot/mahasiswa/keterangan%20pesanan%20selesia.png).

### **7.2 Alur Perubahan Status**

- Waiting → Confirmed: mitra menerima dan mengonfirmasi pesanan.
- Confirmed → Preparing: mitra mulai menyiapkan makanan.
- Preparing → Ready: makanan siap diambil.
- Ready → Completed: Mahasiswa menekan tombol Sudah Diambil atau mitra menandai pesanan selesai.
- Waiting → Cancelled: Mahasiswa membatalkan pesanan.
- Confirmed → Cancelled: Mahasiswa membatalkan pesanan sesuai perilaku HTML pringku (11)(2).html; stok dikembalikan.

### **7.3 Ketentuan Pembayaran**

PringKu menyediakan metode pembayaran QRIS dan Tunai (Cash). Jika Mahasiswa memilih QRIS, sistem menampilkan modal simulasi dengan kode QR contoh, jumlah pembayaran, dan penghitung waktu 3 menit. Kode QR tersebut bukan kode pembayaran valid. Dalam alur prototipe, Mahasiswa menekan **Selesaikan Pembayaran** untuk menyelesaikan simulasi. Setelah itu pesanan dibuat dan pembayaran QRIS langsung dicatat sebagai Sudah Dibayar. Jika waktu habis, Mahasiswa dapat memilih **Buat QRIS Baru** untuk mengulang simulasi. Jika Mahasiswa membatalkan modal QRIS, pesanan tidak dibuat.

Pembayaran QRIS belum terhubung dengan payment gateway atau penyedia QRIS sehingga status lunas pada prototipe tidak membuktikan adanya transaksi sungguhan. Integrasi dan verifikasi pembayaran QRIS otomatis berada di luar ruang lingkup MVP.

Jika Mahasiswa memilih Tunai, pesanan langsung dibuat dengan status pembayaran Belum Dibayar. Mahasiswa membayar kepada Mitra Kantin saat mengambil pesanan. Mitra menekan **Tandai Sudah Dibayar** setelah menerima uang, sehingga status berubah menjadi Sudah Dibayar. Status pembayaran terpisah dari status pesanan. Pada prototipe, pesanan Tunai masih dapat diselesaikan meskipun belum ditandai lunas; sistem menampilkan peringatan kepada Mitra Kantin dalam kondisi tersebut.

## **8\. Alur Pengguna**

### **8.1 Alur Mahasiswa**

1. Mahasiswa membuka halaman awal.
2. Mahasiswa memilih Masuk sebagai Mahasiswa.
3. Sistem menampilkan tombol Masuk dengan SSO UI.
4. Mahasiswa melakukan autentikasi melalui SSO UI.
5. Sistem memverifikasi identitas dan hak akses Mahasiswa.
6. Mahasiswa masuk ke dasbor mahasiswa.
7. Mahasiswa melihat makanan tersedia, kategori, rekomendasi, dan ringkasan aktivitas.
8. Mahasiswa membuka Jelajahi atau menggunakan pencarian.
9. Mahasiswa menyaring atau mengurutkan makanan.
10. Mahasiswa memilih kartu makanan untuk membuka modal detail.
11. Mahasiswa menentukan jumlah porsi.
12. Mahasiswa memilih Keranjang atau menambahkan makanan melalui ikon keranjang.
13. Mahasiswa membuka Keranjang dan mengubah jumlah/menghapus item jika diperlukan.
14. Mahasiswa memilih waktu pengambilan dan metode pembayaran.
15. Sistem memvalidasi stok seluruh item.
16. Mahasiswa memilih metode pembayaran dan menekan Checkout.
17. Jika memilih QRIS, Mahasiswa menyelesaikan simulasi pembayaran pada modal QRIS; jika memilih Tunai, proses dilanjutkan tanpa modal pembayaran.
18. Setelah proses pembayaran/checkout berhasil, sistem membuat satu pesanan untuk setiap item keranjang dan mengurangi stok sesuai jumlah pesanan.
19. Sistem mengosongkan keranjang.
20. Mahasiswa membuka Pesanan Saya dan melihat pesanan berstatus Waiting.
21. Mitra memperbarui status pesanan.
22. Mahasiswa menerima atau melihat notifikasi perubahan status.
23. Ketika status Ready, Mahasiswa datang ke kantin dan mengambil makanan.
24. Mahasiswa menekan Sudah Diambil.
25. Sistem mengubah status menjadi Completed.

**Rujukan screenshot alur Mahasiswa:** langkah 1–2 → [`mahasiswa/landing page.png`](../screenshot/mahasiswa/landing%20page.png); langkah 3–4 → [`mahasiswa/log in dengan sso.png`](../screenshot/mahasiswa/log%20in%20dengan%20sso.png); langkah 6–7 → [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png); langkah 8–9 → [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png), [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png), [`mahasiswa/filter kantin.png`](../screenshot/mahasiswa/filter%20kantin.png), [`mahasiswa/filter rentnag harga.png`](../screenshot/mahasiswa/filter%20rentnag%20harga.png), [`mahasiswa/filter ketersediaan.png`](../screenshot/mahasiswa/filter%20ketersediaan.png), [`mahasiswa/filter rekomendasi.png`](../screenshot/mahasiswa/filter%20rekomendasi.png); langkah 12–16 → [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png); langkah 17 → [`mahasiswa/pembayaran.png`](../screenshot/mahasiswa/pembayaran.png); langkah 20 → [`mahasiswa/pesanan.png`](../screenshot/mahasiswa/pesanan.png); langkah 22 → [`mahasiswa/notifikasi.png`](../screenshot/mahasiswa/notifikasi.png); langkah 24–25 → [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) dan [`mahasiswa/keterangan pesanan selesia.png`](../screenshot/mahasiswa/keterangan%20pesanan%20selesia.png).

### **8.2 Alur Mitra Kantin**

1. Mitra membuka halaman awal.
2. Mitra memilih Masuk sebagai Mitra Kantin.
3. Sistem menampilkan tombol Masuk dengan Google.
4. Mitra melakukan autentikasi.
5. Sistem memverifikasi hak akses Mitra Kantin.
6. Mitra masuk ke dasbor mitra kantin.
7. Mitra melihat jumlah makanan aktif, pesanan baru, penjualan hari ini, dan porsi makanan diselamatkan.
8. Mitra membuka Tambah Makanan.
9. Mitra mengunggah foto, memilih kantin, mengisi nama, stok, harga, dan kategori.
10. Mitra menyimpan makanan.
11. Makanan muncul pada katalog dan dapat ditemukan Mahasiswa jika stok tersedia.
12. Mitra membuka Pesanan untuk melihat pesanan masuk.
13. Mitra menyaring pesanan berdasarkan status.
14. Mitra memperbarui status pesanan dari Waiting ke Confirmed, Preparing, dan Ready.
15. Setelah makanan diserahkan, pesanan ditandai Completed oleh Mahasiswa atau Mitra.
16. Mitra membuka Menu untuk mencari dan melihat daftar makanan.
17. Mitra membuka Laporan untuk melihat ringkasan dan grafik penjualan.

**Rujukan screenshot alur Mitra Kantin:** langkah 1–2 → [`mitra kantin/landing page.png`](../screenshot/mitra%20kantin/landing%20page.png); langkah 3–4 → [`mitra kantin/log in dengan google.png`](../screenshot/mitra%20kantin/log%20in%20dengan%20google.png); langkah 6–7 → [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png); langkah 8–10 → [`mitra kantin/tambah makanan.png`](../screenshot/mitra%20kantin/tambah%20makanan.png); langkah 12–15 → [`mitra kantin/tampilan pesanan.png`](../screenshot/mitra%20kantin/tampilan%20pesanan.png) dan keenam screenshot status pesanan; langkah 16 → [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png); langkah 17 → [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png).

## **9\. Kebutuhan Nonfungsional**

**NFR-01 — Kinerja  
**Halaman, katalog makanan, keranjang, dan daftar pesanan harus dimuat dalam waktu yang wajar. Operasi pencarian dan penyaringan tidak boleh membuat antarmuka terasa terhambat pada volume data MVP.

**NFR-02 — Keamanan  
**Password atau token autentikasi tidak boleh disimpan dalam bentuk plaintext. Hak akses harus diperiksa pada backend, bukan hanya dengan menyembunyikan menu pada frontend. Data pesanan dan menu harus dibatasi berdasarkan pemilik akun/kantin.

**NFR-03 — Responsivitas  
**Tampilan harus menyesuaikan komputer dan perangkat seluler. Desktop menggunakan bilah sisi; perangkat seluler menggunakan navigasi bawah. Kartu pesanan mitra harus tetap dapat dibaca pada layar kecil dengan menyusun kotak Status Pesanan dan Pembayaran menjadi satu kolom.

**NFR-04 — Kemudahan Penggunaan  
**Navigasi, label, status, penyaringan, dan tombol harus konsisten. Sistem harus menampilkan pesan ketika data kosong, pencarian tidak menemukan hasil, stok tidak mencukupi, atau formulir tidak valid.

**NFR-05 — Integritas Data  
**Data stok, pesanan, pembayaran, dan laporan harus konsisten. Checkout dan pengembalian stok harus dilakukan menggunakan transaksi basis data.

**NFR-06 — Validasi  
**Sistem memvalidasi input nama, nomor telepon, foto, harga, jumlah porsi, kuantitas keranjang, waktu pengambilan, dan metode pembayaran.

**NFR-07 — Pengunggahan Berkas  
**Sistem membatasi jenis dan ukuran file foto. File harus diperiksa sebagai gambar yang valid dan disimpan dengan nama aman. Lokasi berkas file disimpan pada basis data.

**NFR-08 — Kemudahan Pemeliharaan  
**Logika autentikasi, pengelolaan makanan, keranjang, pesanan, laporan, dan notifikasi harus dipisahkan ke modul/fungsi backend yang sesuai agar mudah diuji dan dikembangkan.

## **10\. Teknologi yang Digunakan**

| **Komponen**           | **Teknologi**   | **Keterangan**                                                    |
| ---------------------- | --------------- | ----------------------------------------------------------------- |
| Bahasa Pemrograman     | Python          | Bahasa utama backend.                                             |
| ---                    | ---             | ---                                                               |
| Kerangka Kerja Backend | Flask           | Routing, autentikasi, logika bisnis, dan API.                     |
| ---                    | ---             | ---                                                               |
| Database               | SQLite          | Menyimpan akun, kantin, makanan, pesanan, dan notifikasi.         |
| ---                    | ---             | ---                                                               |
| Antarmuka Pengguna     | HTML            | Struktur halaman.                                                 |
| ---                    | ---             | ---                                                               |
| Penataan Tampilan      | CSS             | Warna, layout, komponen, dan responsivitas.                       |
| ---                    | ---             | ---                                                               |
| Interaksi              | JavaScript      | Navigasi, penyaringan, keranjang, modal, dan interaksi antarmuka. |
| ---                    | ---             | ---                                                               |
| Penerapan              | Layanan Hosting | Menyediakan akses aplikasi melalui internet.                      |
| ---                    | ---             | ---                                                               |

Integrasi SSO UI dan Google membutuhkan konfigurasi autentikasi, kredensial, URL panggilan balik, serta pengaturan keamanan dari penyedia identitas terkait. Integrasi tersebut tidak boleh dianggap otomatis tersedia hanya karena tombol login sudah ada pada mockup.

## **11\. Rancangan Data**

Rancangan data disesuaikan dengan perilaku keranjang pada HTML pringku (11)(2).html, yaitu setiap item makanan yang saat checkout dibuat sebagai satu pesanan tersendiri.

### **11.1 Tabel Users**

| **Atribut**      | **Tipe Data** | **Keterangan**                         |
| ---------------- | ------------- | -------------------------------------- |
| user_id          | INTEGER       | Kunci Utama.                           |
| ---              | ---           | ---                                    |
| name             | TEXT          | Nama lengkap pengguna.                 |
| ---              | ---           | ---                                    |
| email            | TEXT          | Email dari identitas autentikasi.      |
| ---              | ---           | ---                                    |
| role             | TEXT          | Mahasiswa atau Mitra Kantin.           |
| ---              | ---           | ---                                    |
| phone_number     | TEXT          | Nomor telepon.                         |
| ---              | ---           | ---                                    |
| profile_image    | TEXT          | Lokasi berkas foto profil.             |
| ---              | ---           | ---                                    |
| auth_provider    | TEXT          | SSO UI atau Google.                    |
| ---              | ---           | ---                                    |
| provider_user_id | TEXT          | ID pengguna dari penyedia autentikasi. |
| ---              | ---           | ---                                    |
| created_at       | DATETIME      | Waktu pembuatan akun.                  |
| ---              | ---           | ---                                    |
| updated_at       | DATETIME      | Waktu perubahan data terakhir.         |
| ---              | ---           | ---                                    |

### **11.2 Tabel Kantins**

| **Atribut**    | **Tipe Data** | **Keterangan**                                    |
| -------------- | ------------- | ------------------------------------------------- |
| canteen_id     | INTEGER       | Kunci Utama.                                      |
| ---            | ---           | ---                                               |
| canteen_name   | TEXT          | Nama kantin/tenant.                               |
| ---            | ---           | ---                                               |
| location_label | TEXT          | Label lokasi seperti Kanmer, Kansas, atau Kantek. |
| ---            | ---           | ---                                               |
| description    | TEXT          | Deskripsi kantin, opsional.                       |
| ---            | ---           | ---                                               |

Daftar lokasi kantin pada Bagian 4.1 menjadi data referensi. Jika satu mitra hanya boleh mengelola satu kantin, hubungan akun mitra dengan kantin perlu disimpan menggunakan tabel penghubung atau foreign key yang sesuai.

### **11.3 Tabel Foods**

| **Atribut** | **Tipe Data** | **Keterangan**                              |
| ----------- | ------------- | ------------------------------------------- |
| food_id     | INTEGER       | Kunci Utama.                                |
| ---         | ---           | ---                                         |
| canteen_id  | INTEGER       | Kunci Asing ke Kantins.                     |
| ---         | ---           | ---                                         |
| created_by  | INTEGER       | Kunci Asing ke Users sebagai mitra pembuat. |
| ---         | ---           | ---                                         |
| food_name   | TEXT          | Nama makanan.                               |
| ---         | ---           | ---                                         |
| price       | INTEGER       | Harga satuan dalam Rupiah.                  |
| ---         | ---           | ---                                         |
| stock       | INTEGER       | Jumlah porsi tersedia.                      |
| ---         | ---           | ---                                         |
| category    | TEXT          | Makanan, Minuman, atau Camilan.             |
| ---         | ---           | ---                                         |
| image_path  | TEXT          | Lokasi berkas foto makanan.                 |
| ---         | ---           | ---                                         |
| created_at  | DATETIME      | Waktu makanan ditambahkan.                  |
| ---         | ---           | ---                                         |
| updated_at  | DATETIME      | Waktu perubahan terakhir.                   |
| ---         | ---           | ---                                         |

Status ketersediaan dihitung dari stock, bukan disimpan sebagai nilai bebas:

- 0 = Habis.
- 1–5 = Stok Terbatas.
- Lebih dari 5 = Tersedia.

### **11.4 Tabel Orders**

| **Atribut**    | **Tipe Data** | **Keterangan**                                                                                                                      |
| -------------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| order_id       | TEXT          | Kunci Utama, contoh TRX-0001.                                                                                                       |
| ---            | ---           | ---                                                                                                                                 |
| user_id        | INTEGER       | Kunci Asing ke Users sebagai mahasiswa pemesan.                                                                                     |
| ---            | ---           | ---                                                                                                                                 |
| food_id        | INTEGER       | Kunci Asing ke Foods.                                                                                                               |
| ---            | ---           | ---                                                                                                                                 |
| canteen_id     | INTEGER       | Kunci Asing ke Kantins.                                                                                                             |
| ---            | ---           | ---                                                                                                                                 |
| quantity       | INTEGER       | Jumlah porsi yang dipesan.                                                                                                          |
| ---            | ---           | ---                                                                                                                                 |
| unit_price     | INTEGER       | Harga satuan saat checkout.                                                                                                         |
| ---            | ---           | ---                                                                                                                                 |
| total_price    | INTEGER       | Harga satuan dikalikan jumlah porsi.                                                                                                |
| ---            | ---           | ---                                                                                                                                 |
| pickup_slot    | TEXT          | Slot pengambilan yang dipilih.                                                                                                      |
| ---            | ---           | ---                                                                                                                                 |
| payment_method | TEXT          | QRIS atau Tunai (Cash).                                                                                                             |
| ---            | ---           | ---                                                                                                                                 |
| paid           | BOOLEAN       | Status pembayaran; TRUE untuk QRIS setelah simulasi berhasil atau Tunai setelah dikonfirmasi Mitra, FALSE jika Tunai belum dibayar. |
| ---            | ---           | ---                                                                                                                                 |
| status         | TEXT          | Waiting, Confirmed, Preparing, Ready, Completed, atau Cancelled.                                                                    |
| ---            | ---           | ---                                                                                                                                 |
| created_at     | DATETIME      | Waktu checkout.                                                                                                                     |
| ---            | ---           | ---                                                                                                                                 |
| updated_at     | DATETIME      | Waktu perubahan terakhir.                                                                                                           |
| ---            | ---           | ---                                                                                                                                 |

Harga satuan disimpan sebagai snapshot agar perubahan harga menu setelah checkout tidak mengubah total pesanan lama.

### **11.5 Tabel Notifications**

| **Atribut**       | **Tipe Data** | **Keterangan**                                             |
| ----------------- | ------------- | ---------------------------------------------------------- |
| notification_id   | INTEGER       | Kunci Utama.                                               |
| ---               | ---           | ---                                                        |
| user_id           | INTEGER       | Kunci Asing ke Users sebagai penerima.                     |
| ---               | ---           | ---                                                        |
| order_id          | TEXT          | Kunci Asing ke Orders, dapat kosong untuk notifikasi umum. |
| ---               | ---           | ---                                                        |
| title             | TEXT          | Judul notifikasi.                                          |
| ---               | ---           | ---                                                        |
| message           | TEXT          | Isi notifikasi.                                            |
| ---               | ---           | ---                                                        |
| notification_type | TEXT          | Jenis notifikasi.                                          |
| ---               | ---           | ---                                                        |
| is_read           | BOOLEAN       | Status sudah dibaca atau belum.                            |
| ---               | ---           | ---                                                        |
| created_at        | DATETIME      | Waktu notifikasi dibuat.                                   |
| ---               | ---           | ---                                                        |

### **11.6 Relasi Antar Tabel**

- Users – Orders (1:N): satu Mahasiswa dapat membuat banyak pesanan.
- Kantins – Foods (1:N): satu kantin memiliki banyak makanan.
- Kantins – Orders (1:N): satu kantin menerima banyak pesanan.
- Foods – Orders (1:N): satu jenis makanan dapat muncul pada banyak pesanan.
- Users – Notifications (1:N): satu pengguna menerima banyak notifikasi.
- Orders – Notifications (1:N): satu pesanan dapat menghasilkan beberapa notifikasi.

### **11.7 Contoh Data Pesanan**

Jika Mahasiswa memasukkan Nasi Ayam seharga Rp15.000 dan Jus Alpukat seharga Rp13.000 ke keranjang, kemudian melakukan checkout, sistem membuat dua pesanan terpisah sesuai perilaku HTML saat ini:

| **Nomor Pesanan** | **Makanan** | **Jumlah** | **Harga Satuan** | **Total** |
| ----------------- | ----------- | ---------- | ---------------- | --------- |
| TRX-0001          | Nasi Ayam   | 1          | Rp15.000         | Rp15.000  |
| ---               | ---         | ---        | ---              | ---       |
| TRX-0002          | Jus Alpukat | 1          | Rp13.000         | Rp13.000  |
| ---               | ---         | ---        | ---              | ---       |

Keduanya menggunakan waktu pengambilan dan metode pembayaran yang dipilih pada checkout. Jika kemudian diputuskan bahwa satu checkout harus menghasilkan satu pesanan gabungan, struktur tabel perlu diperluas dengan tabel Order_Items.

### **11.8 Mekanisme Stok**

1. Mitra mengisi jumlah stok saat menambahkan makanan.
2. Sistem menampilkan status berdasarkan jumlah stok.
3. Mahasiswa hanya dapat menambahkan makanan dengan stok lebih dari 0.
4. Sistem memvalidasi stok ketika item dimasukkan ke keranjang dan ketika checkout.
5. Ketika checkout berhasil, sistem mengurangi stok sesuai kuantitas pesanan.
6. Jika pesanan dibatalkan pada status Waiting atau Confirmed, sistem mengembalikan stok.
7. Semua perubahan stok dan status pesanan harus dijalankan dalam satu transaksi basis data yang konsisten.

## **12\. Rancangan Antarmuka**

Seluruh tangkapan layar rujukan berada pada folder `screenshot/` yang bersebelahan dengan folder `prd/`, dengan struktur berikut:

- `screenshot/mahasiswa/` — 16 berkas untuk jalur Mahasiswa.
- `screenshot/mitra kantin/` — 15 berkas untuk jalur Mitra Kantin.

Semua screenshot diambil dari prototipe HTML pada tampilan komputer (lebar sekitar 1900 px). Setiap halaman pada Bagian 12.1 sampai 12.3 memuat baris **Rujukan screenshot** yang menunjuk ke berkas terkait. Spesifikasi visual (warna, tipografi, jarak, komponen, responsif) ada pada Bagian 12.4, dan tabel pemetaan lengkap seluruh 31 screenshot ke bagian PRD ada pada Bagian 12.5.

### **12.1 Halaman Umum**

1. **Halaman awal** — logo, judul, deskripsi, slogan, tombol masuk sebagai Mahasiswa, dan tombol masuk sebagai Mitra Kantin.
   - **Rujukan screenshot:** [`mahasiswa/landing page.png`](../screenshot/mahasiswa/landing%20page.png), [`mitra kantin/landing page.png`](../screenshot/mitra%20kantin/landing%20page.png).
2. **Halaman Masuk** — menampilkan peran yang dipilih dan tombol SSO UI untuk Mahasiswa atau Google untuk Mitra Kantin.
   - **Rujukan screenshot:** [`mahasiswa/log in dengan sso.png`](../screenshot/mahasiswa/log%20in%20dengan%20sso.png), [`mitra kantin/log in dengan google.png`](../screenshot/mitra%20kantin/log%20in%20dengan%20google.png).
3. **Tata Letak Aplikasi** — bilah sisi komputer, topbar, area konten, profil pengguna, dan navigasi bawah untuk perangkat seluler.
   - **Rujukan screenshot:** terlihat pada hampir semua screenshot, paling jelas pada [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) (bilah sisi, topbar dengan kolom pencarian, profil, ikon lonceng, dan tombol Keluar) dan [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png). Tampilan seluler belum memiliki screenshot.
4. **Ubah Profil** — pratinjau foto, nama lengkap, nomor telepon, unggah/hapus foto, batal, dan simpan.
   - **Rujukan screenshot:** [`mahasiswa/profil.png`](../screenshot/mahasiswa/profil.png), [`mitra kantin/profil.png`](../screenshot/mitra%20kantin/profil.png).

### **12.2 Halaman Mahasiswa**

1. **Dasbor mahasiswa** — bagian utama, kategori, kartu makanan tersedia, Asisten AI, karusel Rekomendasi Hari Ini, statistik makanan tersedia dan pesanan, serta ringkasan dampak.
   - **Rujukan screenshot:** [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png).
2. **Jelajahi Makanan** — daftar makanan, kolom pencarian, penyaringan kategori, kantin, harga, ketersediaan, dan pengurutan.
   - **Rujukan screenshot:** [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png), [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png), [`mahasiswa/filter kantin.png`](../screenshot/mahasiswa/filter%20kantin.png), [`mahasiswa/filter rentnag harga.png`](../screenshot/mahasiswa/filter%20rentnag%20harga.png), [`mahasiswa/filter ketersediaan.png`](../screenshot/mahasiswa/filter%20ketersediaan.png), [`mahasiswa/filter rekomendasi.png`](../screenshot/mahasiswa/filter%20rekomendasi.png).
3. **Modal Detail Makanan** — foto, nama, kantin, harga, stok, jumlah, waktu pengambilan, metode pembayaran, total, tombol Keranjang, dan Pesan Sekarang.
   - **Rujukan screenshot:** belum ada screenshot khusus; ikuti pola modal pada [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) dan Bagian 12.4.6.
4. **Keranjang** — daftar item, kontrol kuantitas, hapus item, jumlah item/porsi, subtotal, waktu pengambilan, metode pembayaran, total, Checkout, dan Kosongkan Keranjang.
   - **Rujukan screenshot:** [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png), [`mahasiswa/pembayaran.png`](../screenshot/mahasiswa/pembayaran.png) (modal QRIS).
5. **Pesanan Saya** — penyaringan Semua Pesanan, Untuk Diambil, Selesai, Dibatalkan; kartu pesanan dan detail.
   - **Rujukan screenshot:** [`mahasiswa/pesanan.png`](../screenshot/mahasiswa/pesanan.png).
6. **Modal Detail Pesanan** — nomor pesanan, kantin, waktu pengambilan, metode pembayaran, status, total harga, Batalkan Pesanan atau Sudah Diambil sesuai status.
   - **Rujukan screenshot:** [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png), [`mahasiswa/keterangan pesanan selesia.png`](../screenshot/mahasiswa/keterangan%20pesanan%20selesia.png).
7. **Notifikasi** — daftar notifikasi Mahasiswa.
   - **Rujukan screenshot:** [`mahasiswa/notifikasi.png`](../screenshot/mahasiswa/notifikasi.png).

### **12.3 Halaman Mitra Kantin**

1. **Dasbor mitra kantin** — sapaan, statistik makanan aktif, pesanan baru, penjualan hari ini, porsi diselamatkan, makanan tersedia, notifikasi, dan pesanan terbaru.
   - **Rujukan screenshot:** [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png).
2. **Tambah Makanan** — foto, pilih kantin, nama makanan, porsi tersedia, harga, kategori, dan tombol Simpan.
   - **Rujukan screenshot:** [`mitra kantin/tambah makanan.png`](../screenshot/mitra%20kantin/tambah%20makanan.png).
3. **Menu** — katalog makanan dan pencarian nama makanan. Implementasi harus menyediakan kontrol edit, hapus, dan pembaruan stok walaupun kontrol tersebut belum terlihat pada HTML pringku (11)(2).html.
   - **Rujukan screenshot:** [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png).
4. **Pesanan** (judul halaman "Detail Pesanan") — penyaringan status dan daftar kartu pesanan berisi nama pembeli, pesanan, total harga, indikator tahapan, kotak Status Pesanan dengan tombol langkah berikutnya, dan kotak Pembayaran.
   - **Rujukan screenshot:** [`mitra kantin/tampilan pesanan.png`](../screenshot/mitra%20kantin/tampilan%20pesanan.png), [`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png), [`mitra kantin/pesanan - dikonfirmasi.png`](../screenshot/mitra%20kantin/pesanan%20-%20dikonfirmasi.png), [`mitra kantin/pesanan - disiapkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20disiapkan.png), [`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png), [`mitra kantin/pesanan - selesai.png`](../screenshot/mitra%20kantin/pesanan%20-%20selesai.png), [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png); notifikasi mitra pada [`mitra kantin/notifikasi.png`](../screenshot/mitra%20kantin/notifikasi.png).
5. **Laporan Penjualan** — Wawasan AI, statistik total penjualan, total pesanan, rata-rata per pesanan, makanan diselamatkan, serta grafik 7 Hari/30 Hari.
   - **Rujukan screenshot:** [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png).

### **12.4 Spesifikasi Desain Visual**

Seluruh nilai pada bagian ini diambil dari stylesheet prototipe HTML (variabel CSS pada `:root` dan aturan komponen). Pada implementasi Flask, nilai-nilai ini harus dipakai ulang sebagai CSS custom properties agar tampilan konsisten dengan screenshot pada Bagian 12.5.

#### **12.4.1 Prinsip Desain**

1. **Hangat dan ramah.** Kuning muda dan krem dipakai sebagai suasana utama yang berkesan makanan dan kantin.
2. **Satu warna untuk satu peran.** Oranye (`#F5A623`) hanya untuk aksi utama dan penanda aktif; hijau sage untuk keberlanjutan, status sukses, dan judul; merah hanya untuk hal berbahaya atau galat.
3. **Satu aksi utama per area.** Setiap kartu atau modal memiliki paling banyak satu tombol oranye; aksi pendukung memakai tombol putih berbingkai.
4. **Status selalu berupa teks dan warna.** Warna tidak boleh menjadi satu-satunya pembeda status (misalnya badge "Habis" tetap memuat tulisan).
5. **Petunjuk langsung di tempat.** Tombol yang berdampak pada data (misalnya "Terima Pesanan", "Tandai Sudah Dibayar") disertai satu kalimat petunjuk di atasnya.
6. **Konsisten antar peran.** Mahasiswa dan Mitra memakai komponen, warna, dan tipografi yang sama; yang berbeda hanya menu dan isi.

#### **12.4.2 Palet Warna**

**a. Daftar warna (dikelompokkan per fungsi)**

Cara membaca tabel: setiap kolom hanya punya satu arti.

- **Nama warna** = sebutan warnanya (kuning, oranye, hijau sage, dan seterusnya).
- **Token CSS** = nama variabel pada kode, supaya warna bisa diganti di satu tempat saja.
- **Hex** = kode warnanya.
- **Dipakai untuk** = bagian antarmuka yang memakai warna tersebut.

Kelompok warna adalah fungsi umumnya: warna merek, latar, teks, bingkai, dan status.

*Kelompok 1 — Warna merek: kuning (warna dominan)*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Kuning | `--primary` | `#FDE49C` | Latar menu aktif, garis atas kartu statistik, badge "Menunggu Konfirmasi" |
| Kuning tua | `--primary-hover` | `#F4D47C` | Hover tombol oranye, bingkai kartu hero |
| Kuning muda | `--primary-soft` | `#FEF3D0` | Latar kartu hero dan kartu Asisten/Wawasan AI, hover menu |

*Kelompok 2 — Warna merek: oranye (aksi utama)*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Oranye | `--accent` | `#F5A623` | Tombol utama, chip filter aktif, segmen tahapan aktif, cincin fokus input |
| Oranye muda | `--accent-soft` | `#FCE3B8` | Latar badge peringatan, lingkaran panah pada kartu wawasan |

*Kelompok 3 — Warna merek: hijau sage (keberlanjutan, sukses, judul)*

Lima tingkat hijau dari yang paling muda ke paling tua. Nama token dipertahankan seperti pada kode, jadi `--sage-medium` sebenarnya lebih muda daripada `--sage`.

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Sage 100 (paling muda) | `--sage-soft` | `#E6F0E5` | Latar badge sukses, kotak "Hemat Makanan", hover tombol putih |
| Sage 300 | `--sage-medium` | `#A4C3A2` | Bingkai kartu Asisten/Wawasan AI, hover tombol karusel |
| Sage 500 (warna dasar) | `--sage` | `#7FAF7C` | Avatar, tombol keranjang bulat, segmen tahapan selesai, bingkai opsi terpilih |
| Sage 700 | `--sage-deep` | `#4E7A4C` | Angka ringkasan dampak, teks tebal pada saran AI |
| Sage 900 (paling tua) | `--sage-dark` | `#3F5C3F` | Judul halaman/kartu/modal, teks badge sukses, latar toast |

*Kelompok 4 — Latar*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Krem putih | `--bg-main` | `#FFFDF5` | Latar seluruh halaman |
| Putih | `--bg-sidebar` | `#FFFFFF` | Bilah sisi (sidebar, yaitu panel menu di kiri layar), navigasi bawah, kartu, modal. Nama token berasal dari pemakaian pertamanya pada bilah sisi. |
| Krem | `--bg-card` | `#FFF9EB` | Kotak aksi pada kartu pesanan, latar placeholder dan ringkasan ringan |

*Kelompok 5 — Teks*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Cokelat tua | `--text-dark` | `#33281A` | Teks isi, angka, teks pada tombol |
| Cokelat keabuan | `--text-muted` | `#7A6E5D` | Deskripsi, label sekunder, petunjuk, ikon tidak aktif |

*Kelompok 6 — Bingkai dan garis pemisah*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Krem bingkai | `--border-color` | `#F0E5D0` | Bingkai kartu dan input, garis pemisah |
| Hijau bingkai | `--border-sage` | `#D5E3D4` | Bingkai tombol putih, garis tepi bilah sisi |

*Kelompok 7 — Warna status (penanda makna)*

| **Nama warna** | **Token CSS** | **Hex** | **Dipakai untuk** |
| --- | --- | --- | --- |
| Hijau sukses | `--success` | `#5A9E6D` | Penanda berhasil |
| Oranye peringatan | `--warning` | `#F5A623` | Penanda peringatan |
| Biru info | `--info` | `#5C9CE6` | Penanda informasi |
| Merah bahaya | `--danger` | `#E85D4A` | Bingkai input tidak valid, tanda wajib (*) |

**b. Latar halaman.** Warna dasar `#FFFDF5` dengan dua gradasi radial lembut: `#FFFDF5` dari pojok kiri atas dan `#FFF5DF` dari pojok kanan bawah (`background-attachment: fixed`). Placeholder foto makanan memakai gradasi linear 135° dari `#FDF3D2` ke `#FBE8B4` dengan ikon sendok-garpu `#C9B99A`.

**c. Pasangan warna status.** Badge selalu memakai pasangan latar dan teks berikut agar terbaca.

| **Status** | **Label tampil** | **Latar** | **Teks** |
| --- | --- | --- | --- |
| Waiting | Menunggu Konfirmasi | `#FDE49C` | `#7A5200` |
| Confirmed | Dikonfirmasi | `#E6F0E5` | `#3F5C3F` |
| Preparing | Sedang Disiapkan | `#FCE3B8` | `#925A00` |
| Ready | Siap Diambil | `#E0F2FE` | `#0369A1` |
| Completed | Selesai | `#E6F0E5` | `#3F5C3F` |
| Cancelled | Dibatalkan | `#FDE2DE` | `#B23A2B` |
| Stok Tersedia | Tersedia (n porsi) | `#E6F0E5` | `#3F5C3F` |
| Stok Terbatas | Stok Terbatas (n porsi) | `#FDE49C` | `#7A5200` |
| Stok Habis | Habis | `#FEE2E2` | `#B91C1C` |
| Pembayaran sudah | QRIS · Sudah Dibayar / Tunai · Sudah Dibayar | `#E6F0E5` | `#3F5C3F` |
| Pembayaran belum | Tunai · Belum Dibayar | `#FCE3B8` | `#925A00` |

**d. Rasio kontras (dihitung dari nilai hex di atas, rumus WCAG 2.x).** Batas minimum teks biasa adalah 4,5:1.

| **Teks / latar** | **Rasio** | **Keterangan** |
| --- | --- | --- |
| `#33281A` pada `#FFFDF5` | 14,13 : 1 | Teks isi — lulus |
| `#33281A` pada `#FFFFFF` | 14,39 : 1 | Teks di kartu — lulus |
| `#33281A` pada `#F5A623` | 7,10 : 1 | Teks tombol primer — lulus |
| `#33281A` pada `#FDE49C` | 11,48 : 1 | Teks menu aktif — lulus |
| `#3F5C3F` pada `#FFFDF5` | 7,33 : 1 | Judul hijau — lulus |
| `#7A6E5D` pada `#FFFFFF` | 4,98 : 1 | Teks redup — lulus |
| `#7A5200` pada `#FDE49C` | 5,52 : 1 | Badge menunggu — lulus |
| `#925A00` pada `#FCE3B8` | 4,56 : 1 | Badge peringatan — lulus |
| `#B23A2B` pada `#FDE2DE` | 4,84 : 1 | Badge dibatalkan — lulus |
| `#0369A1` pada `#E0F2FE` | 5,17 : 1 | Badge siap — lulus |
| `#F5A623` pada `#FFFFFF` | 2,03 : 1 | **Tidak lulus** untuk teks |
| `#FFFFFF` pada `#7FAF7C` | 2,52 : 1 | **Tidak lulus** untuk teks kecil |

Catatan: warna oranye `#F5A623` hanya boleh menjadi latar tombol (dengan teks `#33281A`), bukan warna teks kecil. Tautan seperti "Tambah Baru +" dan "Lihat Semua →" pada prototipe memakai teks oranye di atas putih (2,03 : 1) sehingga pada implementasi sebaiknya diganti ke `#925A00` (5,70 : 1 pada putih). Inisial putih pada avatar `#7FAF7C` bercetak tebal 700; bila diperlukan kontras lebih tinggi, gunakan latar `#4E7A4C`.

#### **12.4.3 Tipografi**

- **Keluarga huruf:** Onest (Google Fonts), bobot 400, 500, 600, dan 700. Seluruh kontrol formulir (`button`, `input`, `select`, `textarea`) mewarisi keluarga huruf yang sama.
- **Dasar:** ukuran 14 px, tinggi baris 1,5, bobot 400, antialiasing aktif.
- **Judul:** tinggi baris 1,25, jarak huruf −0,01 em, perataan baris seimbang (`text-wrap: balance`). Paragraf memakai `text-wrap: pretty`.
- **Bobot yang dipakai hanya empat:** 400 (isi), 500 (menu dan keterangan), 600 (tombol dan label), 700 (judul dan angka). Bobot 800 atau "bold" bawaan tidak dipakai.

| **Peran teks** | **Ukuran** | **Bobot** | **Warna** | **Contoh pemakaian** |
| --- | --- | --- | --- | --- |
| Judul halaman awal (h1) | 32 px | 700 | `#3F5C3F` | "Selamat Datang di PringKu!" |
| Judul halaman pada topbar (h2) | 24 px | 700 | `#3F5C3F` | "Keranjang", "Detail Pesanan", "Laporan Penjualan" |
| Judul bagian/kartu/modal (h3) | 16 px | 700 | `#3F5C3F` | "Notifikasi", "Pesanan Terbaru", "Ringkasan Pesanan" |
| Judul kartu AI | 16 px | 700 | `#925A00` | "Rekomendasi Pintar", "Pelacak Laporan Penjualan" |
| Angka statistik | 18–24 px (`clamp(18px, 4.6vw, 24px)`) | 700 | `#33281A` | "12", "Rp 4.250.000"; jarak huruf −0,02 em, angka sejajar (`tabular-nums`) |
| Nilai kartu wawasan | 20 px | 700 | `#33281A` | "Nasi Ayam Geprek", "10 menit" |
| Nama makanan di kartu | 14 px (13 px di seluler) | 700 | `#33281A` | "Nasi Merah Ayam" |
| Teks isi, input, tombol | 14 px | 400 / 400 / 600 | `#33281A` | Deskripsi, kolom formulir, "Checkout" |
| Label formulir | 13 px | 600 | `#33281A` | "Nama Lengkap", "Waktu Pengambilan" |
| Menu bilah sisi | 14 px | 500 (aktif 700) | `#33281A` | "Beranda", "Jelajahi" |
| Menu navigasi bawah | 11 px | 500 (aktif 700) | `#7A6E5D` (aktif `#33281A`) | "Tambah Makanan" |
| Teks sekunder dan petunjuk | 12–13 px | 400–500 | `#7A6E5D` | Keterangan statistik, petunjuk kartu pesanan |
| Badge status | 12 px | 600 | sesuai pasangan warna | "Sedang Disiapkan" |
| Badge ketersediaan | 11 px | 600 | sesuai pasangan warna | "Tersedia (7 porsi)" |
| Judul kotak kecil | 11 px, huruf kapital, jarak 0,04 em | 700 | `#7A6E5D` | "STATUS PESANAN", "PEMBAYARAN" |
| Pesan galat kolom | 12 px | 400 | `#B23A2B` | "Nama lengkap wajib diisi." |
| Penghitung waktu QRIS | 24 px | 700 | `#3F5C3F` (≤30 detik `#B23A2B`) | "02:56" |

Aturan penulisan: bahasa Indonesia; mata uang `Rp 15.000` (pemisah ribuan titik, awalan "Rp" diikuti spasi); rentang waktu pengambilan ditulis `10.00 - 12.00 WIB` pada detail pesanan; huruf kapital hanya di awal kata untuk judul dan tombol; ukuran teks tidak boleh kurang dari 11 px.

#### **12.4.4 Tata Letak, Jarak, Bentuk, dan Bayangan**

**Kerangka halaman (komputer)**

- Bilah sisi lebar tetap **260 px**, latar putih, bingkai kanan 1 px `#D5E3D4`, padding 20 px, bayangan `2px 0 12px rgba(127,175,124,0.06)`. Di bagian bawah terdapat kotak "Hemat Makanan" (latar `#E6F0E5`, radius 12 px, padding 16 px).
- Area konten mengisi sisa lebar dan menggulir vertikal. Padding halaman: atas 12 px, kiri-kanan 40 px, bawah 40 px.
- Topbar: kolom pencarian di kiri (hanya Beranda dan Jelajahi), blok profil (avatar 40 px, nama, peran), ikon lonceng, dan tombol "Keluar" di kanan. Pada halaman selain beranda, judul halaman 24 px tampil di topbar.

**Grid dan jarak**

| **Elemen** | **Spesifikasi** |
| --- | --- |
| Kotak statistik | Grid **2 kolom × 2 baris** pada semua ukuran layar, jarak 16 px (12 px di seluler) |
| Dasbor mitra | Dua kolom 2fr : 1fr, jarak 24 px (menjadi satu kolom di ≤ 1100 px) |
| Grid makanan | Komputer: otomatis, lebar minimum kartu 220 px, jarak 16 px; dasbor mahasiswa 2 kolom; seluler 2 kolom jarak 12 px; layar ≤ 400 px 1 kolom |
| Keranjang | Dua kolom 1,6fr : 1fr (min. 280 px), jarak 20 px; ringkasan menempel (`sticky`) di komputer |
| Opsi pembayaran | 2 kolom sama lebar, jarak 8 px |
| Kotak aksi kartu pesanan | 2 kolom sama lebar, jarak 12 px |
| Skala jarak yang dipakai | 4, 6, 8, 10, 12, 14, 16, 20, 24, 30, 40 px |

**Radius (sudut membulat)**

| **Nilai** | **Dipakai untuk** |
| --- | --- |
| 8 px | Tombol, kolom input |
| 10 px | Item menu bilah sisi, opsi pembayaran, toast, badge ketersediaan kecil |
| 12 px | Kartu statistik, kotak "Hemat Makanan", kotak aksi, kartu wawasan, kotak unggah foto |
| 14 px | Kartu makanan, item keranjang, kotak QRIS |
| 16 px | Kartu hero, kartu Asisten/Wawasan AI, modal |
| 20 px | Chip filter dan badge status berbentuk pil |
| 50% | Avatar, tombol keranjang bulat, tombol karusel, lingkaran panah |

**Bingkai dan bayangan**

- Bingkai kartu: 1 px `#F0E5D0`. Bingkai tombol putih dan bilah sisi: 1 px `#D5E3D4`. Pemisah dalam kartu: garis putus-putus 1 px `#F0E5D0`.
- Kartu biasa: `0 2px 8px rgba(0,0,0,0.03)`.
- Tombol primer: `0 3px 8px rgba(245,166,35,0.25)`; saat hover `0 5px 14px rgba(245,166,35,0.4)` dan naik 1 px.
- Kartu hero: `0 6px 18px rgba(245,166,35,0.1)`. Kartu Asisten/Wawasan AI: `0 4px 14px rgba(245,166,35,0.15)`.
- Cincin fokus input: `0 0 0 3px rgba(245,166,35,0.15)`.
- Latar gelap modal: `rgba(51,40,26,0.5)`. Toast: `0 8px 24px rgba(127,175,124,0.3)`.

#### **12.4.5 Ikonografi dan Logo**

- Gaya ikon: garis (outline) tanpa isi, `viewBox` 24 × 24, `stroke: currentColor`, ketebalan 2, ujung dan sambungan membulat, sehingga warna mengikuti teks di sekitarnya.
- Ukuran: 16 px (dalam teks dan badge), 20 px (standar, menu), 24 px (besar), 28 px (placeholder foto kosong). Ikon di navigasi bawah 22 px.
- Ikon yang dipakai: beranda (home), sendok-garpu (utensils, juga placeholder foto), tas belanja (shopping-bag, Pesanan), keranjang (shopping-cart), lonceng (bell), tambah-kotak (plus-square), papan catatan (clipboard), buku (book, Menu), grafik batang (chart, Laporan), daun (leaf, Hemat Makanan), piala (trophy), pengatur waktu (timer), kilau (sparkles, Asisten AI), pin lokasi (map-pin), label (tag), centang (check), peringatan (alert), panah kiri dan kanan (arrow-left, arrow-right), keluar (log-out), QR (qr), uang tunai (cash), gambar (image), tong sampah (trash).
- Logo: lingkaran kuning muda berisi ikon sendok-garpu, ditampilkan di tengah halaman awal dan login serta di bagian atas bilah sisi.
- Avatar: lingkaran 40 px, latar `#7FAF7C`, inisial putih tebal; bila pengguna mengunggah foto, foto mengisi lingkaran.

#### **12.4.6 Komponen Antarmuka**

| **Komponen** | **Spesifikasi dan keadaan** |
| --- | --- |
| Tombol primer | Latar `#F5A623`, teks `#33281A` 14 px/600, padding 10 × 16 px, radius 8 px. Hover: latar `#F4D47C`, naik 1 px. Dipakai untuk aksi utama (Masuk, Simpan, Checkout, Terima Pesanan). |
| Tombol sekunder (putih) | Latar `#FFFFFF`, bingkai 1 px `#D5E3D4`, teks `#33281A`. Hover: latar `#E6F0E5`, bingkai `#7FAF7C`. |
| Tombol berbahaya | Gaya sekunder dengan teks `#B23A2B` dan bingkai `#F0C2BB` (Hapus Foto, Kosongkan Keranjang, Batalkan Pesanan). Hover: latar `#FDE2DE`. |
| Tombol nonaktif | Latar `#EEEBE6`, teks `#A8A29A`, bingkai `#E0DCD5`, tanpa bayangan, kursor tidak diizinkan. Contoh: "Hapus Foto" saat belum ada foto (lihat screenshot profil dan tambah makanan). |
| Kolom input, pilihan, area teks | Latar `#FAFAFA`, bingkai 1 px `#F0E5D0`, padding 12 × 16 px, radius 8 px, teks 14 px. Fokus: bingkai `#F5A623` dan cincin 3 px. Tidak valid: bingkai `#E85D4A`, cincin merah muda, dan pesan 12 px `#B23A2B` di bawah kolom. Kolom wajib diberi tanda `*` merah `#E85D4A` di label. |
| Chip filter/kategori | Bentuk pil (radius 20 px). Tidak aktif: latar krem, teks `#33281A`. Aktif: latar `#F5A623`. Daftar chip dapat digulir mendatar pada layar sempit. |
| Kartu makanan | Latar putih, bingkai `#F0E5D0`, radius 14 px. Foto rasio 4 : 3 (isi penuh, terpotong rapi) atau placeholder gradasi; di bawahnya nama, harga, lokasi kantin, dan badge ketersediaan. Tombol keranjang bulat `#7FAF7C` (ikon putih, hover `#3F5C3F`) di pojok kanan atas foto. Kartu "Habis" diredupkan dan tidak memiliki tombol keranjang. Pada layar ≤ 400 px kartu menjadi horizontal: foto 116 px di kiri, teks di kanan. |
| Kartu statistik | Latar putih, bingkai `#F0E5D0` dengan garis atas 4 px `#FDE49C`, radius 12 px, padding 18 × 20 px (14 px di seluler). Susunan: angka (tebal), label 13 px, sub-label 12 px. |
| Kartu hero | Latar `#FEF3D0`, bingkai `#F4D47C`, radius 16 px, padding 24 px (20 px seluler), judul hijau tua dan deskripsi. |
| Kartu Asisten/Wawasan AI | Latar `#FEF3D0`, bingkai `#A4C3A2`, radius 16 px, lingkaran dekoratif pojok kanan atas, label putih berbentuk pil ("Asisten AI"/"Wawasan AI"). Pada laporan, tiap wawasan berupa kartu putih transparan 80% (radius 12 px) berisi label dengan ikon, nilai besar, garis putus-putus, lalu saran dengan ikon panah dalam lingkaran 22 px `#FCE3B8`. Dua kolom di komputer, satu kolom di ≤ 700 px. |
| Modal | Latar putih, bingkai `#F0E5D0`, radius 16 px, padding 30 px, lebar 440 px (QRIS 380 px), tinggi maksimum 90% layar dan dapat digulir. Judul 16 px hijau tua, tombol aksi di bagian bawah berdampingan. |
| Menu bilah sisi | Padding 12 × 16 px, radius 10 px, ikon 20 px + teks 14 px/500, jarak 12 px. Hover: latar `#FEF3D0`. Aktif: latar `#FDE49C`, teks 700, bayangan oranye lembut. Badge keranjang: bulat merah `#E5484D`, angka putih 11 px/700, minimum lebar 18 px. |
| Navigasi bawah (seluler) | Menempel di bawah layar, latar putih, bingkai atas `#F0E5D0`. Kolom sama lebar mengikuti jumlah menu (4 untuk Mahasiswa, 5 untuk Mitra). Kotak ikon berukuran tetap 56 × 32 px (radius 16 px) agar ikon sejajar; aktif berlatar `#FDE49C`. Label 11 px dengan ruang dua baris. Padding bawah mengikuti area aman perangkat. |
| Opsi pembayaran | Dua kartu pilihan (QRIS dan Tunai) berisi ikon dan teks, radius 10 px. Terpilih: bingkai `#7FAF7C`, latar `#E6F0E5`, teks `#3F5C3F`, cincin 2 px. Belum dipilih saat checkout: bingkai `#E85D4A`. |
| Kotak QRIS | Kotak 220 × 220 px, padding 10 px, radius 14 px, bingkai `#F0E5D0`, kode QR `#33281A` di atas putih. Penghitung 24 px `#3F5C3F` (merah di ≤ 30 detik). Kedaluwarsa: QR dipudarkan (opasitas 12%) dengan tulisan "Waktu pembayaran habis" `#B23A2B`, tombol utama berganti "Buat QRIS Baru". Catatan kecil 11 px: kode hanya contoh. |
| Indikator tahapan pesanan (mitra) | Empat segmen batang tinggi 6 px (radius 3 px) dengan label 11 px di bawahnya. Selesai `#7FAF7C`, aktif `#F5A623` (label tebal), belum `#EEE6D3`. |
| Kotak aksi kartu pesanan | Latar `#FFF9EB`, bingkai `#F0E5D0`, radius 12 px, padding 12 px; berisi judul kecil kapital, badge, petunjuk 12 px, lalu tombol penuh lebar 13 px. |
| Unggah foto | Kotak putus-putus 2 px `#D5E3D4`, rasio 4 : 3, lebar maksimum 320 px, radius 12 px, latar `#FAFAFA`; berisi ikon gambar dan teks ajakan. Setelah ada foto, bingkai menjadi garis penuh dan foto mengisi kotak. Di bawahnya dua tombol sejajar: "Unggah/Ubah Foto" dan "Hapus Foto". |
| Toast | Kotak di tengah bawah, latar `#3F5C3F`, teks putih 14 px, padding 16 px, radius 10 px, muncul dengan transisi 0,3 detik. Di seluler lebar 90% dan berada di atas navigasi bawah. |
| Keadaan kosong | Ikon besar `#C9B99A`, judul, kalimat penjelas, dan satu tombol primer (contoh: "Keranjangmu masih kosong" dengan tombol "Jelajahi Makanan"). |

#### **12.4.7 Perilaku Responsif**

| **Lebar layar** | **Perubahan** |
| --- | --- |
| > 1100 px | Bilah sisi 260 px, dasbor dua kolom, grid makanan otomatis. |
| ≤ 1100 px | Dasbor satu kolom; kartu Asisten AI dan Rekomendasi Hari Ini dipindah ke atas daftar makanan. |
| ≤ 900 px | Keranjang satu kolom; panel ringkasan tidak lagi menempel. |
| ≤ 768 px (seluler) | Bilah sisi disembunyikan dan diganti navigasi bawah. Topbar menjadi dua baris: profil dan aksi di baris pertama, kolom pencarian di baris kedua (hanya Beranda dan Jelajahi). Judul halaman tampil di topbar. Grid makanan 2 kolom. Kartu hero tersusun vertikal dan rata kiri. Tinggi layar memakai satuan `dvh` agar tidak terpotong bilah alamat peramban. |
| ≤ 700 px | Kartu wawasan AI satu kolom; dua kotak aksi pada kartu pesanan mitra menjadi satu kolom. |
| ≤ 480 px | Item keranjang berubah menjadi dua kolom (foto 64 px), kontrol jumlah dan Hapus pindah ke baris bawah. |
| ≤ 400 px | Grid makanan satu kolom, kartu makanan horizontal (foto kiri). |

Kotak statistik tetap 2 × 2 pada seluruh lebar layar.

#### **12.4.8 Aksesibilitas dan Kemudahan Penggunaan**

1. Rasio kontras mengikuti tabel pada Bagian 12.4.2; pengecualian yang diketahui (teks oranye di atas putih dan inisial putih pada avatar sage) harus diperbaiki pada implementasi sesuai catatan di bagian tersebut.
2. Status pesanan dan pembayaran selalu ditampilkan sebagai teks, bukan hanya warna.
3. Kontrol memiliki keadaan hover dan fokus yang terlihat (cincin fokus 3 px untuk input, garis luar 2 px untuk opsi pembayaran saat difokus dengan papan ketik).
4. Tombol yang tidak dapat dipakai ditampilkan nonaktif (abu-abu) dan bukan disembunyikan, supaya pengguna memahami bahwa fiturnya ada (contoh: "Hapus Foto").
5. Target sentuh kecil seperti tombol jumlah di keranjang berukuran 30 × 30 px; untuk perangkat seluler disarankan diperbesar hingga 44 × 44 px pada implementasi.
6. Kesalahan input ditampilkan di bawah kolom terkait dengan pesan spesifik, bukan hanya perubahan warna bingkai.

### **12.5 Pemetaan Screenshot ke PRD**

Tabel berikut menunjukkan, untuk setiap berkas pada folder `screenshot/`, halaman yang ditampilkan dan bagian PRD yang dirujuknya. Tautan relatif dihitung dari folder `prd/`. Nama berkas ditulis persis seperti pada folder (termasuk `filter rentnag harga.png` dan `keterangan pesanan selesia.png`); jika berkas diganti namanya, tautan pada PRD ini harus ikut diperbarui.

**A. Jalur Mahasiswa (16 screenshot)**

| **No** | **Berkas screenshot** | **Halaman / kondisi** | **Bagian PRD yang dirujuk** | **Isi yang ditampilkan** |
| --- | --- | --- | --- | --- |
| 1 | [`mahasiswa/landing page.png`](../screenshot/mahasiswa/landing%20page.png) | Halaman awal (pilihan peran) | FR-01, FR-02; §2.3; §8.1 langkah 1–2; §12.1 butir 1 | Logo, judul "Selamat Datang di PringKu!", deskripsi, tombol "Masuk sebagai Mahasiswa" (oranye) dan "Masuk sebagai Mitra Kantin" (putih). |
| 2 | [`mahasiswa/log in dengan sso.png`](../screenshot/mahasiswa/log%20in%20dengan%20sso.png) | Halaman login jalur Mahasiswa | FR-02, FR-03; §8.1 langkah 3–4; §12.1 butir 2 | Kartu putih bertuliskan "Masuk sebagai Mahasiswa" dengan tombol "Login dengan SSO UI". |
| 3 | [`mahasiswa/tampilan beranda.png`](../screenshot/mahasiswa/tampilan%20beranda.png) | Dasbor Mahasiswa | FR-05, FR-07, FR-09, FR-10, FR-11, FR-27, FR-28, FR-29; §12.2 butir 1 | Sapaan "Halo, PringKu!", ilustrasi makanan, tab kategori, Makanan Tersedia + "Lihat Semua", kartu Asisten AI, karusel Rekomendasi Hari Ini, bilah sisi dengan ringkasan dampak. |
| 4 | [`mahasiswa/fitur pencarian.png`](../screenshot/mahasiswa/fitur%20pencarian.png) | Jelajahi Makanan dengan kata kunci "ayam" | FR-08, FR-12, FR-13; §12.2 butir 2 | Kolom pencarian terisi, hasil "Menampilkan 4 makanan" yang namanya mengandung kata kunci. |
| 5 | [`mahasiswa/filter jenis makanan.png`](../screenshot/mahasiswa/filter%20jenis%20makanan.png) | Dropdown filter Jenis Makanan | FR-11, FR-14 (butir 1); §12.2 butir 2 | Pilihan Jenis Makanan, Makanan Berat, Minuman, Camilan; daftar "Menampilkan 12 makanan". |
| 6 | [`mahasiswa/filter kantin.png`](../screenshot/mahasiswa/filter%20kantin.png) | Dropdown filter Kantin | FR-14 (butir 2); §4.1; §12.2 butir 2 | Semua Kantin dan 16 lokasi kantin (Kanmer sampai Asrama) sesuai data referensi Bagian 4.1. |
| 7 | [`mahasiswa/filter rentnag harga.png`](../screenshot/mahasiswa/filter%20rentnag%20harga.png) | Dropdown filter Rentang Harga | FR-14 (butir 3); §12.2 butir 2 | Di bawah Rp 5.000; Rp 5.000 - Rp 10.000; Rp 10.000 - Rp 20.000; di atas Rp 20.000. |
| 8 | [`mahasiswa/filter ketersediaan.png`](../screenshot/mahasiswa/filter%20ketersediaan.png) | Dropdown filter Ketersediaan | FR-14 (butir 4); §6.2; §12.2 butir 2 | Pilihan Tersedia, Stok Terbatas, Habis; badge stok pada kartu mengikuti aturan stok. |
| 9 | [`mahasiswa/filter rekomendasi.png`](../screenshot/mahasiswa/filter%20rekomendasi.png) | Dropdown Pengurutan | FR-15; §12.2 butir 2 | Urutkan: Rekomendasi, Harga: Rendah - Tinggi, Harga: Tinggi - Rendah, Nama: A - Z. |
| 10 | [`mahasiswa/keranjang.png`](../screenshot/mahasiswa/keranjang.png) | Halaman Keranjang | FR-17, FR-18, FR-19, FR-20, FR-21; §6.3; §8.1 langkah 12–16; §12.2 butir 4 | Item dengan kontrol jumlah dan "Hapus", Ringkasan Pesanan, waktu pengambilan, pilihan QRIS/Tunai, total, "Checkout", "Kosongkan Keranjang", badge pada menu Keranjang. |
| 11 | [`mahasiswa/pembayaran.png`](../screenshot/mahasiswa/pembayaran.png) | Modal Pembayaran QRIS (simulasi) | FR-20; §6.6; §7.3; §17.5; §12.2 butir 4 | Kode QR contoh, penghitung waktu 3 menit (tampak 02:56), total Rp 15.000, tombol "Batalkan" dan "Selesaikan Pembayaran". |
| 12 | [`mahasiswa/pesanan.png`](../screenshot/mahasiswa/pesanan.png) | Halaman Pesanan Saya | FR-22; §6.5; §12.2 butir 5 | Tab Semua Pesanan, Untuk Diambil, Selesai, Dibatalkan; kartu pesanan TRX-0392 berbadge "Untuk Diambil" dan tombol "Lihat Detail". |
| 13 | [`mahasiswa/detail pesanan.png`](../screenshot/mahasiswa/detail%20pesanan.png) | Modal Detail Pesanan (status Menunggu Konfirmasi) | FR-23, FR-24; §6.5 butir 4; §12.2 butir 6 | Nomor pesanan, kantin, waktu pengambilan, pembayaran QRIS - Lunas, status, total; tombol "Batalkan Pesanan" dan "Tutup". |
| 14 | [`mahasiswa/keterangan pesanan selesia.png`](../screenshot/mahasiswa/keterangan%20pesanan%20selesia.png) | Modal Detail Pesanan (status Selesai) | FR-23, FR-25; §7.1 (Completed); §12.2 butir 6 | Status "Selesai" sehingga hanya tersedia tombol "Tutup". |
| 15 | [`mahasiswa/notifikasi.png`](../screenshot/mahasiswa/notifikasi.png) | Halaman Notifikasi Mahasiswa | FR-26; §12.2 butir 7 | Tiga notifikasi: Pesanan Dikonfirmasi, Pesanan Siap Diambil, Promo Hari Ini. |
| 16 | [`mahasiswa/profil.png`](../screenshot/mahasiswa/profil.png) | Ubah Profil Mahasiswa | FR-06; NFR-06; §12.1 butir 4; §17.7 | Pratinjau foto, Nama Lengkap* dan Nomor Telepon*, Unggah Foto, Hapus Foto (abu-abu, nonaktif), Batal, Simpan Perubahan. |

**B. Jalur Mitra Kantin (15 screenshot)**

| **No** | **Berkas screenshot** | **Halaman / kondisi** | **Bagian PRD yang dirujuk** | **Isi yang ditampilkan** |
| --- | --- | --- | --- | --- |
| 1 | [`mitra kantin/landing page.png`](../screenshot/mitra%20kantin/landing%20page.png) | Halaman awal (pilihan peran) | FR-01, FR-02; §8.2 langkah 1–2; §12.1 butir 1 | Sama dengan halaman awal Mahasiswa; Mitra memilih tombol "Masuk sebagai Mitra Kantin". |
| 2 | [`mitra kantin/log in dengan google.png`](../screenshot/mitra%20kantin/log%20in%20dengan%20google.png) | Halaman login jalur Mitra Kantin | FR-02, FR-04; §8.2 langkah 3–4; §12.1 butir 2 | Kartu putih bertuliskan "Masuk sebagai Mitra Kantin" dengan tombol "Login dengan Google". |
| 3 | [`mitra kantin/beranda.png`](../screenshot/mitra%20kantin/beranda.png) | Dasbor Mitra Kantin | FR-05, FR-07, FR-29, FR-30, FR-31, FR-32, FR-33, FR-40; §12.3 butir 1 | Sapaan, empat kotak statistik (12 / 0 / Rp500rb / 18), panel Notifikasi, Pesanan Terbaru, Makanan Tersedia dengan tautan "Tambah Baru +". |
| 4 | [`mitra kantin/tambah makanan.png`](../screenshot/mitra%20kantin/tambah%20makanan.png) | Formulir Tambah Makanan | FR-34; §8.2 langkah 8–10; §12.3 butir 2 | Kotak foto + Unggah/Hapus Foto, Pilih Kantin, Nama Makanan, Porsi Tersedia, Harga (Rp), Kategori, tombol "Simpan". |
| 5 | [`mitra kantin/menu.png`](../screenshot/mitra%20kantin/menu.png) | Halaman Menu (katalog mitra) | FR-35, FR-36; §8.2 langkah 16; §12.3 butir 3 | Kolom pencarian dan kartu makanan dengan badge stok. Tidak ada kontrol Edit, Hapus, atau Stok (sesuai catatan FR-36). |
| 6 | [`mitra kantin/tampilan pesanan.png`](../screenshot/mitra%20kantin/tampilan%20pesanan.png) | Halaman Pesanan Mitra (filter Semua) | FR-37, FR-38, FR-39; §12.3 butir 4 | Tab status, serta kartu pesanan dengan indikator tahapan, kotak Status Pesanan dan kotak Pembayaran. |
| 7 | [`mitra kantin/pesanan - menunggu.png`](../screenshot/mitra%20kantin/pesanan%20-%20menunggu.png) | Pesanan status Waiting | FR-20, FR-38, FR-39; §6.6 butir 10–12; §7.1; §7.2 (Waiting → Confirmed) | Tombol "Terima Pesanan"; pesanan Tunai berbadge "Belum Dibayar" dengan tombol "Tandai Sudah Dibayar". |
| 8 | [`mitra kantin/pesanan - dikonfirmasi.png`](../screenshot/mitra%20kantin/pesanan%20-%20dikonfirmasi.png) | Pesanan status Confirmed | FR-38, FR-39; §7.1; §7.2 (Confirmed → Preparing) | Tombol "Mulai Siapkan"; pembayaran QRIS berbadge "Sudah Dibayar"; tautan mundur satu tahap. |
| 9 | [`mitra kantin/pesanan - disiapkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20disiapkan.png) | Pesanan status Preparing | FR-38, FR-39; §7.1; §7.2 (Preparing → Ready) | Tombol "Tandai Siap Diambil"; pembayaran Tunai sudah dibayar. |
| 10 | [`mitra kantin/pesanan - siap.png`](../screenshot/mitra%20kantin/pesanan%20-%20siap.png) | Pesanan status Ready | FR-25, FR-38, FR-39; §6.5 butir 6; §7.2 (Ready → Completed) | Tombol "Selesaikan Pesanan" dengan petunjuk "Klik setelah pembeli mengambil makanannya". |
| 11 | [`mitra kantin/pesanan - selesai.png`](../screenshot/mitra%20kantin/pesanan%20-%20selesai.png) | Pesanan status Completed | FR-38, FR-39; §6.5 butir 7; §7.1 | Semua segmen hijau, keterangan "Pesanan sudah selesai", tanpa tombol aksi. |
| 12 | [`mitra kantin/pesanan - dibatalkan.png`](../screenshot/mitra%20kantin/pesanan%20-%20dibatalkan.png) | Pesanan status Cancelled | FR-24, FR-38; §6.4 butir 2; §6.5 butir 8 | Badge "Dibatalkan oleh pembeli", kotak pembayaran "tidak ada pembayaran", tanpa tombol aksi. |
| 13 | [`mitra kantin/notifikasi.png`](../screenshot/mitra%20kantin/notifikasi.png) | Halaman Notifikasi Mitra | FR-40; §12.3 butir 1 | Pesanan Baru Diterima, Makananmu Siap, Wawasan AI (contoh). |
| 14 | [`mitra kantin/laporan.png`](../screenshot/mitra%20kantin/laporan.png) | Laporan Penjualan | FR-41, FR-42, FR-43; §6.8; §8.2 langkah 17; §12.3 butir 5 | Kartu Wawasan AI (dua wawasan + saran), empat kotak ringkasan 2 × 2, grafik batang "Visualisasi Penjualan" dengan periode 7 Hari. |
| 15 | [`mitra kantin/profil.png`](../screenshot/mitra%20kantin/profil.png) | Ubah Profil Mitra | FR-06; NFR-06; §12.1 butir 4; §17.7 | Sama dengan profil Mahasiswa, dengan inisial "A" pada pratinjau foto. |

**C. Cakupan dan keterbatasan screenshot**

Agar rujukan antara PRD dan screenshot jujur terhadap isi folder, hal berikut belum memiliki screenshot dan perlu ditambahkan pada pengembangan berikutnya:

1. Tampilan perangkat seluler (navigasi bawah, topbar dua baris, grid makanan dua kolom, kartu makanan horizontal). Perilakunya dijelaskan secara tertulis pada Bagian 12.4.6 dan 12.4.7 (FR-07, NFR-03).
2. Modal Detail Makanan dan modal pesanan dengan pilihan waktu pengambilan serta metode pembayaran (FR-16).
3. Modal Detail Pesanan dengan tombol "Sudah Diambil" pada status Ready (FR-25).
4. Kondisi QRIS kedaluwarsa dengan tombol "Buat QRIS Baru" (FR-20) dan kondisi pembayaran dibatalkan.
5. Kondisi kosong dan galat: keranjang kosong, pencarian tanpa hasil, stok tidak mencukupi saat checkout, kolom profil tidak valid (NFR-04, NFR-06).
6. Karusel Rekomendasi Hari Ini setelah item dipilih dan tampilan kartu "Habis" (FR-11, FR-28).
7. Kontrol Edit, Hapus, dan Stok pada halaman Menu Mitra, karena fiturnya belum dirancang (FR-36).
8. Tab "30 Hari" pada grafik penjualan (FR-42) dan label "contoh" pada Wawasan AI (FR-43).

## **13\. Ketentuan dan Ruang Lingkup Implementasi**

1. PringKu merupakan aplikasi berbasis web.
2. Pengguna utama terdiri atas Mahasiswa dan Mitra Kantin.
3. Jalur autentikasi Mahasiswa menggunakan SSO UI dan Mitra Kantin menggunakan Google sesuai rancangan HTML pringku (11)(2).html.
4. Integrasi SSO UI dan Google membutuhkan konfigurasi penyedia identitas yang sebenarnya.
5. Admin tidak memiliki dashboard khusus dalam ruang lingkup dokumen ini.
6. Daftar kantin menggunakan lokasi yang ditampilkan pada penyaringan HTML pringku (11)(2).html.
7. Mitra Kantin bertanggung jawab memastikan makanan yang ditawarkan masih layak dikonsumsi.
8. Pengambilan makanan dilakukan secara langsung di kantin oleh Mahasiswa.
9. Metode pembayaran yang tersedia adalah QRIS dan Tunai (Cash).
10. QRIS pada antarmuka merupakan simulasi: kode QR tidak valid untuk transaksi sungguhan, pembayaran diselesaikan melalui tombol **Selesaikan Pembayaran**, dan status QRIS langsung dicatat lunas setelah simulasi berhasil.
11. Pembayaran Tunai dilakukan saat pengambilan dan dikonfirmasi Mitra Kantin melalui tombol **Tandai Sudah Dibayar**.
12. Integrasi payment gateway atau verifikasi transaksi QRIS sungguhan belum termasuk dalam ruang lingkup MVP.
13. Setiap item makanan dalam keranjang menghasilkan pesanan tersendiri pada checkout, mengikuti perilaku JavaScript HTML saat ini.
14. Stok dikurangi ketika checkout berhasil dan dikembalikan apabila pesanan dibatalkan pada status Waiting atau Confirmed.
15. Rekomendasi Mahasiswa belum menggunakan model AI sungguhan.
16. Wawasan AI pada laporan masih berupa tampilan contoh atau aturan sederhana.
17. Nilai penjualan, jumlah porsi diselamatkan, CO₂, notifikasi, dan contoh menu pada HTML merupakan data dummy yang harus diganti dengan data aktual dari basis data.
18. Estimasi CO₂ belum dapat dianggap sebagai angka aktual sebelum rumus perhitungannya ditetapkan.
19. Teknologi pengembangan menggunakan Python, Flask, SQLite, HTML, CSS, dan JavaScript.

## **14\. Indikator Keberhasilan**

1. Mahasiswa dapat masuk melalui jalur autentikasi yang sesuai.
2. Mahasiswa dapat melihat, mencari, menyaring, dan mengurutkan makanan.
3. Mahasiswa dapat melihat detail makanan dan status stok.
4. Mahasiswa dapat menambahkan makanan ke keranjang, mengubah jumlah, menghapus item, dan melakukan checkout.
5. Sistem menolak checkout apabila stok tidak mencukupi.
6. Sistem mengurangi stok setelah checkout berhasil dan mengembalikan stok ketika pesanan dibatalkan sesuai ketentuan.
7. Mahasiswa dapat melihat pesanan dan statusnya.
8. Mahasiswa dapat membatalkan pesanan pada status yang diizinkan.
9. Mahasiswa dapat menandai pesanan Ready sebagai Sudah Diambil.
10. Mitra dapat menambahkan makanan dan melihat katalog menu.
11. Mitra dapat memperbarui stok makanan.
12. Mitra dapat melihat dan memperbarui status pesanan.
13. Mitra dapat melihat ringkasan dan laporan penjualan berdasarkan data transaksi.
14. Grafik 7 hari dan 30 hari menampilkan data sesuai periode yang dipilih.
15. Tampilan dapat digunakan pada komputer dan perangkat seluler.
16. Data akun, makanan, keranjang saat sesi berlangsung, pesanan, stok, dan notifikasi tersimpan serta konsisten di basis data.

## **15\. Pengembangan Selanjutnya**

### **15.1 Rekomendasi Berbasis AI untuk Mahasiswa**

Mengembangkan rekomendasi makanan yang mempertimbangkan:

- Preferensi makanan pengguna.
- Riwayat pencarian.
- Riwayat pesanan.
- Lokasi kantin.
- Rentang harga atau anggaran.
- Ketersediaan stok.

### **15.2 Rekomendasi Berbasis AI untuk Mitra Kantin**

Mengembangkan rekomendasi berdasarkan:

- Riwayat penjualan.
- Pola pemesanan.
- Menu paling diminati.
- Perkiraan jumlah porsi yang perlu disiapkan.
- Strategi pengelolaan stok.
- Waktu penjualan dengan permintaan tinggi.

### **15.3 Integrasi Pembayaran QRIS**

Mengintegrasikan pembayaran QRIS melalui gerbang pembayaran agar status pembayaran dapat diverifikasi dan diperbarui secara otomatis oleh sistem, termasuk penanganan transaksi berhasil, kedaluwarsa, dan gagal.

### **15.4 Pengembangan Fitur Menu**

Menambahkan pengelolaan menu yang lebih lengkap, termasuk edit informasi, hapus makanan, riwayat perubahan stok, dan pengaturan ketersediaan berdasarkan waktu.

## **16\. Catatan Implementasi Penting untuk alat pembuat kode berbasis AI**

Bagian ini harus dibaca bersama seluruh PRD sebelum aplikasi dibuat.

1. Bangun aplikasi sebagai aplikasi web Flask yang benar-benar terhubung ke SQLite. Jangan hanya membuat halaman statis.
2. Gunakan folder `screenshot/` (dipetakan pada Bagian 12.5) dan spesifikasi visual pada Bagian 12.4 sebagai acuan tampilan, serta HTML pringku (11)(2).html sebagai referensi tampilan: warna kuning-oranye dan hijau sage, bilah sisi komputer, navigasi bawah perangkat seluler, topbar, kartu makanan, modal, tabel, dan grafik.
3. Buat dua jalur pengguna terpisah: Mahasiswa dan Mitra Kantin. Validasi hak akses dilakukan di backend pada setiap rute/API.
4. Buat data dummy awal yang menyerupai contoh HTML untuk keperluan pengujian, tetapi pisahkan data dummy dari logika produksi.
5. Semua halaman harus menggunakan data basis data, bukan angka yang ditulis permanen di HTML/JavaScript.
6. Semua tombol dan kontrol yang ditampilkan harus berfungsi. Alur QRIS pada MVP hanya simulasi antarmuka; jangan menganggap kode QR contoh atau tombol penyelesaian sebagai bukti transaksi sungguhan. Integrasi eksternal yang belum tersedia harus diberi keterangan yang jelas.
7. Gunakan transaksi basis data ketika checkout mengurangi stok dan ketika pembatalan mengembalikan stok.
8. Cegah stok negatif dengan validasi di backend dan operasi basis data yang aman terhadap checkout bersamaan.
9. Terapkan alur status yang valid dan larang perubahan status yang tidak diperbolehkan.
10. Simpan harga satuan pada pesanan sebagai snapshot agar perubahan harga makanan tidak mengubah transaksi lama.
11. Terapkan validasi input di frontend dan backend.
12. Batasi upload foto hanya pada tipe file gambar yang diperbolehkan dan simpan file dengan aman.
13. Buat laporan dari pesanan Completed, bukan dari angka dummy.
14. Beri label "contoh" pada Wawasan AI dan metrik dampak jika belum dihitung dari data nyata.
15. Sertakan skema basis data, instruksi instalasi, berkas daftar dependensi, konfigurasi environment, dan langkah menjalankan aplikasi.
16. Sertakan akun/demo atau data awal untuk menguji kedua peran tanpa membutuhkan integrasi SSO/Google saat pengujian lokal. Mode demo harus dipisahkan dari autentikasi produksi.
17. Sertakan pengujian untuk login/hak akses, pencarian/penyaringan, keranjang, checkout, stok tidak cukup, pembatalan, perubahan status, laporan, dan tampilan perangkat seluler.
18. Jangan menambahkan fitur besar yang tidak tercantum dalam PRD tanpa menandainya sebagai pengembangan lanjutan.

## **17\. Kriteria Penerimaan**

### **17.1 Autentikasi dan Peran**

- Mahasiswa yang masuk sebagai Mahasiswa hanya melihat menu Mahasiswa.
- Mitra yang masuk sebagai Mitra Kantin hanya melihat menu Mitra.
- Pengguna tidak dapat mengakses data peran lain melalui URL atau request langsung.

### **17.2 Katalog dan Penyaringan**

- Makanan dapat dicari berdasarkan nama dan kantin.
- Penyaringan kategori, kantin, harga, dan stok dapat digunakan bersamaan.
- Status Habis, Stok Terbatas, dan Tersedia sesuai jumlah stok.
- Makanan dengan stok 0 tidak dapat masuk ke keranjang.

### **17.3 Keranjang dan Checkout**

- Mahasiswa dapat menambah lebih dari satu item.
- Mahasiswa dapat mengubah jumlah dan menghapus item.
- Total dihitung dengan benar.
- Checkout ditolak jika salah satu item melebihi stok aktual.
- Checkout berhasil mengurangi stok secara konsisten.
- Setiap item checkout menghasilkan pesanan tersendiri sesuai ketentuan PRD.
- Keranjang dikosongkan setelah checkout berhasil.

### **17.4 Pesanan**

- Pesanan baru memiliki status Waiting.
- Mitra dapat memperbarui status mengikuti alur yang diizinkan.
- Mahasiswa dapat membatalkan pesanan Waiting atau Confirmed.
- Pembatalan mengembalikan stok.
- Mahasiswa dapat menandai pesanan Ready sebagai Completed.
- Pesanan Completed dan Cancelled tidak dapat diproses kembali.

### **17.5 Pembayaran**

- Mahasiswa wajib memilih QRIS atau Tunai sebelum checkout.
- QRIS menampilkan modal simulasi dengan penghitung waktu 3 menit.
- QRIS yang ditampilkan diberi keterangan bahwa kode hanya contoh dan tidak menghasilkan transaksi sungguhan.
- Pembayaran QRIS yang diselesaikan dalam simulasi membuat pesanan dengan status pembayaran sudah dibayar.
- QRIS yang dibatalkan tidak membuat pesanan; QRIS yang kedaluwarsa dapat dibuat ulang.
- Pesanan Tunai dibuat dengan status belum dibayar dan Mitra dapat menandainya sudah dibayar.
- Status pembayaran Tunai yang belum lunas tetap menampilkan peringatan ketika pesanan diselesaikan.

### **17.6 Laporan**

- Penjualan hanya menghitung pesanan Completed.
- Jumlah pesanan dan rata-rata pesanan dihitung dari periode yang sama.
- Grafik dapat berpindah antara 7 hari dan 30 hari.
- Angka contoh tidak ditampilkan sebagai data aktual.

### **17.7 Profil dan Responsivitas**

- Warna, tipografi, jarak, radius, dan komponen mengikuti Bagian 12.4.
- Nama dan nomor telepon wajib diisi.
- Nomor telepon divalidasi.
- Foto profil dapat diunggah, dipratinjau, diganti, dan dihapus.
- Navigasi dan halaman dapat digunakan pada komputer maupun perangkat seluler.