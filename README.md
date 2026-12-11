# PringKu — Aplikasi Web Makanan Surplus Kantin UI

**Hemat uang, selamatkan makanan.**

PringKu adalah aplikasi web berbasis **Python (Flask)** dan **SQLite** yang menghubungkan mahasiswa Universitas Indonesia dengan mitra kantin yang menawarkan makanan surplus layak konsumsi.

Aplikasi ini dirancang secara **modular dan tanpa build-tool frontend** agar source code mudah dibaca, dipahami, dan dimodifikasi secara manual ke depannya.

---

## Fitur Utama

### Jalur Mahasiswa
- **Beranda Mahasiswa**: sapaan personal, tab kategori (`Semua`, `Makanan`, `Minuman`, `Camilan`), makanan tersedia, Rekomendasi Pintar (aturan sederhana + label contoh), karusel Rekomendasi Hari Ini, ringkasan pesanan, dan kotak dampak `Hemat Makanan`.
- **Jelajahi Makanan**: pencarian berdasarkan nama makanan atau kantin, penyaringan kombinasi (jenis makanan, 16 kantin UI, rentang harga tidak tumpang tindih, ketersediaan), dan pengurutan (Rekomendasi, Harga terendah/tertinggi, Nama A–Z).
- **Modal Detail Makanan & Keranjang**: tambah ke keranjang, ubah jumlah, hapus item, kosongkan keranjang, validasi stok real-time, pilih waktu pengambilan (`10.00 - 12.00` s/d `16.00 - 18.00`), dan metode pembayaran (`QRIS` atau `Tunai`).
- **Checkout Transaksional & Simulasi QRIS**: validasi dan pengurangan stok dalam satu transaksi SQLite (`BEGIN IMMEDIATE`), pembuatan 1 pesanan tersendiri (`TRX-XXXX`) per item keranjang, modal simulasi QRIS 3 menit (termasuk kondisi kedaluwarsa & tombol Buat QRIS Baru).
- **Pesanan Saya & Notifikasi**: filter tab (`Semua Pesanan`, `Untuk Diambil`, `Selesai`, `Dibatalkan`), modal detail pesanan, pembatalan pesanan (`Waiting`/`Confirmed`) yang mengembalikan stok secara atomik, konfirmasi `"Sudah Diambil"` (`Ready → Completed`), serta notifikasi aktivitas nyata.

### Jalur Mitra Kantin
- **Dasbor Mitra Kantin**: 4 metrik nyata dari basis data (Total Makanan Aktif, Pesanan Baru hari ini, Total Penjualan Hari Ini, Makanan Diselamatkan), panel Notifikasi, dan Pesanan Terbaru.
- **Tambah Makanan & Menu Mitra**: formulir tambah makanan dengan validasi & unggah foto JPG/PNG aman, pencarian menu, **kontrol cepat +/- stok, Edit, dan Hapus menu** (PRD FR-36).
- **Detail Pesanan Mitra**: filter 7 status, indikator 4 tahapan (`Menunggu`, `Konfirmasi`, `Disiapkan`, `Siap`), tombol langkah berikutnya + tautan mundur 1 tahap (*salah pencet*), konfirmasi pembayaran Tunai (`Tandai Sudah Dibayar`), serta peringatan otomatis bila pesanan Tunai diselesaikan dalam kondisi belum dibayar.
- **Laporan Penjualan**: ringkasan 2×2 yang dihitung khusus dari pesanan `Completed`, grafik batang `7 Hari` dan `30 Hari`, serta Wawasan AI berlabel **Contoh**.

### Umum & Responsivitas
- **Ubah Profil**: validasi nama & nomor telepon (8–15 digit), pratinjau/unggah/hapus foto JPG/PNG.
- **Responsif Desktop & Seluler**: bilah sisi 260 px di komputer, navigasi bawah di layar `≤ 768 px`, serta seluruh token desain visual pada `static/css/variables.css` sesuai PRD Bagian 12.4.

---

## Struktur Proyek (Panduan Modifikasi Manual)

```text
pringku/
├── app.py                   # Entry point Flask server
├── config.py                # Ubah konfigurasi, daftar 16 kantin, slot waktu, faktor CO2 di sini
├── schema.sql               # Skema tabel SQLite (kantins, users, foods, cart_items, orders, notifications)
├── seed_data.py             # Data dummy awal (terpisah dari logika produksi)
├── requirements.txt         # Dependensi Python
├── .env.example             # Contoh environment variable
│
├── pringku/                 # Logika backend (terpisah per tanggung jawab)
│   ├── __init__.py          # App factory, template filters, context processor global
│   ├── db.py                # Helper koneksi & inisialisasi SQLite
│   ├── auth_utils.py        # Decorator @login_required & @role_required
│   ├── helpers.py           # Format Rupiah, status stok, validasi telepon, unggah foto aman
│   ├── routes/              # Rute halaman & API
│   │   ├── auth.py          # Landing, login SSO UI / Google (demo + kerangka produksi), logout
│   │   ├── profile.py       # Halaman Ubah Profil
│   │   ├── student.py       # Halaman Mahasiswa
│   │   ├── mitra.py         # Halaman Mitra Kantin
│   │   └── api.py           # Endpoint JSON API (keranjang, checkout, status, menu, laporan)
│   └── services/            # Logika bisnis & query SQL
│       ├── food_service.py  # Pencarian, filter, pengurutan, CRUD makanan
│       ├── order_service.py # Keranjang, transaksi checkout atomik, alur status pesanan
│       ├── report_service.py# Metrik dasbor, dampak CO2, laporan penjualan 7/30 hari
│       └── notification_service.py
│
├── templates/               # HTML Jinja2 (edit & refresh browser langsung terlihat)
│   ├── base.html            # kerangka sidebar, topbar, navigasi bawah seluler
│   ├── partials/            # Komponen reusable: icons.html, logo.html, food_card.html, modals.html
│   ├── auth/                # landing.html, login.html
│   ├── profile/             # edit.html
│   ├── student/             # dashboard, explore, cart, orders, notifications
│   └── mitra/               # dashboard, add_food, menu, orders, reports, notifications
│
├── static/
│   ├── css/
│   │   ├── variables.css    # Semua warna, font, radius, bayangan (ubah tema cukup di sini!)
│   │   ├── layout.css       # Kerangka sidebar, topbar, navigasi bawah, breakpoints
│   │   ├── components.css   # Tombol, input, kartu, badge, modal, QRIS, stepper, toast
│   │   └── pages.css        # Tata letak khusus tiap halaman
│   ├── js/
│   │   ├── utils.js         # formatRupiah, toast, fetchJson, generator SVG QR simulasi
│   │   ├── modals.js        # Modal detail makanan, QRIS 3 menit, detail pesanan
│   │   ├── student.js       # Keranjang, checkout, karusel rekomendasi
│   │   ├── mitra.js         # Update status pesanan, stok cepat, edit/hapus menu, grafik laporan
│   │   └── forms.js         # Pratinjau foto & validasi form profil/tambah makanan
│   └── uploads/             # Penyimpanan foto makanan & profil yang diunggah
│
└── tests/                   # Suite pengujian otomatis pytest (seluruh kriteria PRD §17)
```

---

## Cara Instalasi & Menjalankan Lokal

### 1. Siapkan Virtual Environment & Dependensi

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

*(Jika Python sistem Anda sudah memiliki Flask, Pillow, dan pytest, Anda juga dapat menjalankan langsung dengan `python3 app.py`.)*

### 2. Jalankan Aplikasi

```bash
python3 app.py
```

Buka browser dan kunjungi: **http://127.0.0.1:5000**

Saat dijalankan pertama kali dalam `DEMO_MODE=true` (bawaan), aplikasi otomatis membuat basis data `instance/pringku.db` sesuai `schema.sql` dan mengisinya dengan data demo awal dari `seed_data.py`.

---

## Akun Demo Lokal

Pada halaman login (`DEMO_MODE=true`), Anda dapat memilih akun pengujian:

- **Mahasiswa (SSO UI Demo)**:
  - `PringKu Student` (`student@ui.ac.id`)
  - `Amanda Putri` (`amanda@ui.ac.id`)
- **Mitra Kantin (Google Demo)**:
  - `Ayam Mas Roni` (`masroni@gmail.com`) — mengelola **Kansas**
  - `Warung Bu Sari` (`busari@gmail.com`) — mengelola **Kanmer**
  - `Kedai Takor` (`takor@gmail.com`) — mengelola **Takor**
  - `Kantin Sejiwa` (`sejiwa@gmail.com`) — mengelola **Kanjiw**

> **Catatan Produksi (SSO UI & Google OAuth):**
> Mode demo dipisahkan dari autentikasi produksi melalui variabel `DEMO_MODE`. Untuk produksi, set `DEMO_MODE=false`, isi `SECRET_KEY`, dan hubungkan rute `/login/mahasiswa` serta `/login/mitra` pada `pringku/routes/auth.py` ke layanan CAS SSO UI dan Google OAuth 2.0.

---

## Catatan Estimasi & Simulasi MVP

1. **Simulasi QRIS**: Kode QR yang tampil di modal pembayaran adalah ilustrasi acak SVG untuk simulasi antarmuka (penghitung 3 menit) dan tidak terhubung ke payment gateway nyata.
2. **Estimasi Emisi CO₂**: Dihitung menggunakan konstanta `CO2_KG_PER_PORTION = 0.8` kg CO₂ per porsi dari transaksi berstatus `Completed` (dapat diubah di `config.py`).
3. **Wawasan AI**: Ditandai secara eksplisit sebagai **Contoh** (aturan sederhana berbasis data transaksi lokal, belum menggunakan model AI/ML).

---

## Menjalankan Pengujian Otomatis (`pytest`)

```bash
pytest -v
```
