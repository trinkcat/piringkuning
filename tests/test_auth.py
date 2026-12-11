"""Pengujian Autentikasi & Hak Akses Berbasis Peran (PRD §17.1)."""

from tests.conftest import login_as_mitra, login_as_student


def test_landing_page_shows_both_role_buttons(client):
    resp = client.get("/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "Selamat Datang di PringKu!" in html
    assert "Masuk sebagai Mahasiswa" in html
    assert "Masuk sebagai Mitra Kantin" in html


def test_unauthenticated_access_blocked(client):
    assert client.get("/mahasiswa/beranda").status_code == 302
    assert client.get("/mitra/beranda").status_code == 302
    assert client.get("/profil").status_code == 302
    assert client.get("/api/cart").status_code == 401
    assert client.get("/api/mitra/reports").status_code == 401


def test_student_cannot_access_mitra_routes(client, db_conn):
    login_as_student(client, db_conn)

    # Mahasiswa melihat menu Mahasiswa
    dash = client.get("/mahasiswa/beranda")
    assert dash.status_code == 200
    body = dash.get_data(as_text=True)
    assert "Jelajahi" in body
    assert "Keranjang" in body
    assert "Tambah Makanan" not in body

    # Mahasiswa diblokir dari rute & API Mitra (403)
    assert client.get("/mitra/beranda").status_code == 403
    assert client.get("/mitra/pesanan").status_code == 403
    assert client.get("/mitra/laporan").status_code == 403
    assert client.get("/api/mitra/reports").status_code == 403


def test_mitra_cannot_access_student_routes(client, db_conn):
    login_as_mitra(client, db_conn)

    dash = client.get("/mitra/beranda")
    assert dash.status_code == 200
    body = dash.get_data(as_text=True)
    assert "Tambah Makanan" in body
    assert "Laporan" in body

    # Mitra diblokir dari rute & API Mahasiswa (403)
    assert client.get("/mahasiswa/beranda").status_code == 403
    assert client.get("/mahasiswa/keranjang").status_code == 403
    assert client.post("/api/cart/add", json={"food_id": 1, "quantity": 1}).status_code == 403


def test_student_cannot_spoof_mitra_login_with_student_id(client, db_conn):
    student = db_conn.execute("SELECT user_id FROM users WHERE role = 'Mahasiswa' LIMIT 1").fetchone()
    resp = client.post("/login/mitra", data={"user_id": student["user_id"]}, follow_redirects=False)
    assert resp.status_code == 302
    # Tidak boleh masuk ke dasbor mitra
    assert client.get("/mitra/beranda").status_code == 302


def test_demo_mode_disabled_blocks_demo_login(app, client):
    app.config["DEMO_MODE"] = False
    resp = client.post("/login/mahasiswa")
    assert resp.status_code == 503
    resp2 = client.post("/login/mitra")
    assert resp2.status_code == 503
