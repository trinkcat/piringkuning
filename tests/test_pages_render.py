"""Pengujian render seluruh halaman HTML (Desktop & elemen responsif seluler) untuk kedua peran."""

from tests.conftest import login_as_mitra, login_as_student


def test_all_guest_and_student_pages_render_cleanly(client, db_conn):
    for url in ("/", "/login/mahasiswa", "/login/mitra"):
        resp = client.get(url)
        assert resp.status_code == 200, f"Gagal merender {url}"

    login_as_student(client, db_conn)
    for url in (
        "/mahasiswa/beranda",
        "/mahasiswa/beranda?category=Minuman",
        "/mahasiswa/jelajahi",
        "/mahasiswa/jelajahi?q=ayam",
        "/mahasiswa/keranjang",
        "/mahasiswa/pesanan",
        "/mahasiswa/pesanan?tab=pickup",
        "/mahasiswa/notifikasi",
        "/profil",
    ):
        resp = client.get(url)
        assert resp.status_code == 200, f"Gagal merender {url}"
        html = resp.get_data(as_text=True)
        assert "bottom-nav cols-4" in html
        assert "HEMAT MAKANAN" in html


def test_all_mitra_pages_render_cleanly(client, db_conn):
    login_as_mitra(client, db_conn)
    for url in (
        "/mitra/beranda",
        "/mitra/tambah-makanan",
        "/mitra/menu",
        "/mitra/menu?q=ayam",
        "/mitra/pesanan",
        "/mitra/pesanan?status=Waiting",
        "/mitra/pesanan?status=Cancelled",
        "/mitra/laporan",
        "/mitra/laporan?period=30",
        "/mitra/notifikasi",
        "/profil",
    ):
        resp = client.get(url)
        assert resp.status_code == 200, f"Gagal merender {url}"
        html = resp.get_data(as_text=True)
        assert "bottom-nav cols-5" in html
        assert "HEMAT MAKANAN" in html
