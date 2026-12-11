"""
Konfigurasi terpusat untuk aplikasi PringKu.

Semua pengaturan utama (database, unggahan foto, konstanta bisnis, dan
pengaturan mode demo vs produksi) ditempatkan di sini agar mudah dimodifikasi
secara manual tanpa perlu mengubah banyak file lain.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


class Config:
    # Kunci rahasia Flask session (ganti melalui environment variable di produksi)
    SECRET_KEY = os.environ.get("SECRET_KEY", "pringku-dev-secret-key-ubah-di-produksi")

    # Lokasi basis data SQLite
    if os.environ.get("VERCEL"):
        DATABASE_PATH = "/tmp/pringku.db"
    else:
        DATABASE_PATH = os.path.join(app.instance_path, "pringku.db")
    
    # DATABASE_PATH = os.environ.get(
    #     "DATABASE_PATH", str(BASE_DIR / "instance" / "pringku.db")
    # )

    # Mode demo lokal: memungkinkan login cepat tanpa server SSO UI / Google OAuth.
    # Set DEMO_MODE=false saat menghubungkan autentikasi SSO UI & Google nyata.
    DEMO_MODE = os.environ.get("DEMO_MODE", "true").lower() in ("1", "true", "yes")

    # Pengaturan placeholder untuk integrasi OAuth produksi (lihat README.md)
    SSO_UI_CAS_URL = os.environ.get("SSO_UI_CAS_URL", "https://sso.ui.ac.id/cas2")
    GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "")
    GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "")

    # Pengaturan unggahan berkas foto (NFR-07)
    UPLOAD_FOLDER = str(BASE_DIR / "static" / "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # Maksimal 5 MB per berkas
    ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png"}

    # Konstanta bisnis PringKu (mudah disesuaikan)
    PICKUP_SLOTS = [
        "10.00 - 12.00",
        "12.00 - 14.00",
        "14.00 - 16.00",
        "16.00 - 18.00",
    ]
    FOOD_CATEGORIES = ["Makanan", "Minuman", "Camilan"]
    PAYMENT_METHODS = ["QRIS", "Tunai"]

    # Durasi simulasi pembayaran QRIS dalam detik (3 menit = 180 detik)
    QRIS_TIMEOUT_SECONDS = 180

    # Faktor konversi estimasi pengurangan emisi CO2 per porsi makanan diselamatkan.
    # Nilai estimasi: 0,8 kg CO2e per porsi makanan (sumber asumsi rata-rata porsi ~350g).
    # Ditampilkan secara eksplisit sebagai estimasi pada antarmuka sesuai PRD FR-29 & §6.8.
    CO2_KG_PER_PORTION = 0.8

    # Daftar 16 lokasi kantin referensi Universitas Indonesia (PRD Bagian 4.1)
    REFERENCE_CANTEENS = [
        ("Kanmer (Merah)", "Kanmer", "Kantin Merah Universitas Indonesia"),
        ("Kanjiw (Sejiwa)", "Kanjiw", "Kantin Sejiwa Universitas Indonesia"),
        ("Takor (FISIP)", "Takor", "Taman Korea FISIP UI"),
        ("Kansas (Sastra)", "Kansas", "Kantin Sastra FIB UI"),
        ("KaFe (FEB)", "KaFe", "Kantin Fakultas Ekonomi dan Bisnis UI"),
        ("Kantek (Teknik)", "Kantek", "Kantin Fakultas Teknik UI"),
        ("Kanvoks (Vokasi)", "Kanvoks", "Kantin Program Pendidikan Vokasi UI"),
        ("Pusgiwa", "Pusgiwa", "Kantin Pusat Kegiatan Mahasiswa UI"),
        ("BaMen (FIA)", "BaMen", "Kantin Balairung / FIA UI"),
        ("Dallas (FMIPA)", "Dallas", "Kantin Dallas FMIPA UI"),
        ("KanCil (Pacil)", "KanCil", "Kantin Fasilkom UI"),
        ("Kankes (FKM)", "Kankes", "Kantin Kesehatan FKM UI"),
        ("KanToa (FKM)", "KanToa", "Kantin Toa FKM UI"),
        ("KanRIK", "KanRIK", "Kantin Rumpun Ilmu Kesehatan UI"),
        ("Prima", "Prima", "Kantin Prima Universitas Indonesia"),
        ("Asrama", "Asrama", "Kantin Asrama Mahasiswa UI"),
    ]


class TestConfig(Config):
    TESTING = True
    DEMO_MODE = True
