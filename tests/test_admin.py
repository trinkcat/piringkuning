"""Pengujian Fitur Dasbor Admin: Autentikasi, RBAC, Manajemen Pengguna, Log Aktivitas, & Migrasi DB."""

import sqlite3
from config import TestConfig
from pringku import create_app
from seed_data import ensure_demo_admin_and_logs
from tests.conftest import login_as_admin, login_as_mitra, login_as_student


def test_admin_rbac_and_access_control(client, db_conn):
    # Belum login -> redirect (HTML) atau 401 (API)
    assert client.get("/admin/beranda").status_code == 302
    assert client.get("/admin/pengguna").status_code == 302
    assert client.get("/admin/log-aktivitas").status_code == 302
    assert client.get("/api/admin/users").status_code == 401
    assert client.get("/api/admin/activity-logs").status_code == 401

    # Mahasiswa tidak boleh mengakses rute/API Admin (403)
    login_as_student(client, db_conn)
    assert client.get("/admin/beranda").status_code == 403
    assert client.get("/admin/pengguna").status_code == 403
    assert client.get("/admin/log-aktivitas").status_code == 403
    assert client.get("/api/admin/users").status_code == 403
    assert client.post("/api/admin/users", json={}).status_code == 403
    client.post("/logout")

    # Mitra Kantin tidak boleh mengakses rute/API Admin (403)
    login_as_mitra(client, db_conn)
    assert client.get("/admin/beranda").status_code == 403
    assert client.get("/api/admin/activity-logs").status_code == 403
    client.post("/logout")

    # Non-admin tidak boleh spoofing login admin
    student = db_conn.execute("SELECT user_id FROM users WHERE role = 'Mahasiswa' LIMIT 1").fetchone()
    resp = client.post("/login/admin", data={"user_id": student["user_id"]}, follow_redirects=False)
    assert resp.status_code == 302
    assert client.get("/admin/beranda").status_code == 302

    # Admin tidak boleh mengakses rute Mahasiswa/Mitra
    login_as_admin(client, db_conn)
    assert client.get("/mahasiswa/beranda").status_code == 403
    assert client.get("/mitra/beranda").status_code == 403
    assert client.get("/api/cart").status_code == 403
    assert client.get("/api/mitra/reports").status_code == 403


def test_admin_pages_render_cleanly(client, db_conn):
    resp_login = client.get("/login/admin")
    assert resp_login.status_code == 200
    assert "Administrator" in resp_login.get_data(as_text=True)

    login_as_admin(client, db_conn)
    for url in (
        "/admin/beranda",
        "/admin/pengguna",
        "/admin/pengguna?role=Mahasiswa",
        "/admin/pengguna?role=Mitra+Kantin&status=active",
        "/admin/log-aktivitas",
        "/admin/log-aktivitas?category=order",
        "/profil",
    ):
        resp = client.get(url)
        assert resp.status_code == 200, f"Gagal merender {url}"
        html = resp.get_data(as_text=True)
        assert "bottom-nav cols-3" in html
        assert "Kelola Pengguna" in html
        assert "Log Aktivitas" in html


def test_admin_crud_mahasiswa_and_mitra_users(client, db_conn):
    login_as_admin(client, db_conn)

    # 1. Tambah Mahasiswa baru
    r_create_student = client.post(
        "/api/admin/users",
        json={
            "name": "Budi Santoso",
            "email": "budi.santoso@ui.ac.id",
            "role": "Mahasiswa",
            "phone_number": "081211112222",
        },
    )
    assert r_create_student.status_code == 201
    student_user = r_create_student.get_json()["user"]
    assert student_user["role"] == "Mahasiswa"
    assert student_user["auth_provider"] == "SSO UI"
    assert student_user["canteen_id"] is None
    assert student_user["is_active"] is True

    # Validasi email duplikat ditolak
    r_dup = client.post(
        "/api/admin/users",
        json={
            "name": "Budi Lain",
            "email": "BUDI.SANTOSO@ui.ac.id",
            "role": "Mahasiswa",
            "phone_number": "081211112223",
        },
    )
    assert r_dup.status_code == 400

    # Validasi Mitra Kantin wajib memilih kantin
    r_mitra_no_canteen = client.post(
        "/api/admin/users",
        json={
            "name": "Warung Baru",
            "email": "warungbaru@gmail.com",
            "role": "Mitra Kantin",
            "phone_number": "081322223333",
        },
    )
    assert r_mitra_no_canteen.status_code == 400

    # 2. Tambah Mitra Kantin baru dengan kantin valid
    canteen = db_conn.execute("SELECT canteen_id FROM kantins WHERE location_label = 'KaFe'").fetchone()
    r_create_mitra = client.post(
        "/api/admin/users",
        json={
            "name": "Warung Mbak Yanti",
            "email": "mbakyanti@gmail.com",
            "role": "Mitra Kantin",
            "phone_number": "081322223333",
            "canteen_id": canteen["canteen_id"],
        },
    )
    assert r_create_mitra.status_code == 201
    mitra_user = r_create_mitra.get_json()["user"]
    assert mitra_user["role"] == "Mitra Kantin"
    assert mitra_user["auth_provider"] == "Google"
    assert mitra_user["canteen_id"] == canteen["canteen_id"]

    # 3. Edit data Mahasiswa
    r_edit = client.post(
        f"/api/admin/users/{student_user['user_id']}/edit",
        json={
            "name": "Budi Santoso Updated",
            "email": "budi.santoso@ui.ac.id",
            "role": "Mahasiswa",
            "phone_number": "+62 812-9999-8888",
        },
    )
    assert r_edit.status_code == 200
    assert r_edit.get_json()["user"]["name"] == "Budi Santoso Updated"

    # 4. Nonaktifkan akun Mahasiswa -> tidak bisa login lagi
    r_deact = client.post(
        f"/api/admin/users/{student_user['user_id']}/status",
        json={"is_active": False},
    )
    assert r_deact.status_code == 200
    assert r_deact.get_json()["user"]["is_active"] is False

    # Logout admin & uji login akun nonaktif harus gagal
    client.post("/logout")
    r_blocked_login = client.post(
        "/login/mahasiswa",
        data={"user_id": student_user["user_id"]},
        follow_redirects=True,
    )
    assert "dinonaktifkan" in r_blocked_login.get_data(as_text=True).lower()
    assert client.get("/mahasiswa/beranda").status_code == 302

    # Aktifkan kembali oleh Admin -> bisa login lagi
    login_as_admin(client, db_conn)
    r_react = client.post(
        f"/api/admin/users/{student_user['user_id']}/status",
        json={"is_active": True},
    )
    assert r_react.status_code == 200
    assert r_react.get_json()["user"]["is_active"] is True

    # 5. Admin tidak dapat menghapus atau menonaktifkan akun Admin
    admin_row = db_conn.execute("SELECT user_id FROM users WHERE role = 'Admin' LIMIT 1").fetchone()
    assert (
        client.post(f"/api/admin/users/{admin_row['user_id']}/status", json={"is_active": False}).status_code
        == 403
    )
    assert client.post(f"/api/admin/users/{admin_row['user_id']}/delete").status_code == 403

    # 6. Hapus akun Mitra yang baru dibuat
    r_del = client.post(f"/api/admin/users/{mitra_user['user_id']}/delete")
    assert r_del.status_code == 200
    assert client.get(f"/api/admin/users/{mitra_user['user_id']}").status_code == 404


def test_system_activity_logs_recorded_and_filterable(client, db_conn):
    # Mahasiswa login dan buat pesanan langsung -> tercatat di log aktivitas
    login_as_student(client, db_conn)
    food = db_conn.execute("SELECT food_id FROM foods WHERE stock >= 2 LIMIT 1").fetchone()
    r_order = client.post(
        "/api/checkout",
        json={
            "mode": "direct",
            "food_id": food["food_id"],
            "quantity": 1,
            "pickup_slot": "10.00 - 12.00",
            "payment_method": "Tunai",
        },
    )
    assert r_order.status_code == 201
    order_id = r_order.get_json()["orders"][0]["order_id"]
    client.post("/logout")

    # Admin melihat log aktivitas melalui API, filter kategori, pencarian, dan ekspor CSV
    login_as_admin(client, db_conn)
    r_logs = client.get(f"/api/admin/activity-logs?category=order&q={order_id}")
    assert r_logs.status_code == 200
    payload = r_logs.get_json()
    assert payload["total"] >= 1
    assert any(item["action"] == "ORDER_CREATED" and item["target_id"] == order_id for item in payload["items"])

    # Filter kategori auth menangkap LOGIN dan LOGOUT
    r_auth_logs = client.get("/api/admin/activity-logs?category=auth")
    assert r_auth_logs.status_code == 200
    actions = {item["action"] for item in r_auth_logs.get_json()["items"]}
    assert "LOGIN" in actions
    assert "LOGOUT" in actions

    # Ekspor CSV berjalan bersih
    r_csv = client.get("/admin/log-aktivitas/export?category=order")
    assert r_csv.status_code == 200
    assert "text/csv" in r_csv.content_type
    csv_text = r_csv.get_data(as_text=True)
    assert "ID Log,Waktu,Aktor,Peran,Kategori,Aksi,Target,Deskripsi,Alamat IP" in csv_text
    assert order_id in csv_text


def test_legacy_database_migration_preserves_data_and_adds_admin(tmp_path):
    """Memastikan basis data SQLite versi lama (tanpa Admin/is_active) termigrasi aman."""
    db_file = tmp_path / "legacy_pringku.db"
    conn = sqlite3.connect(db_file)
    conn.executescript(
        """
        CREATE TABLE kantins (
            canteen_id INTEGER PRIMARY KEY AUTOINCREMENT,
            canteen_name TEXT NOT NULL UNIQUE,
            location_label TEXT NOT NULL UNIQUE,
            description TEXT DEFAULT ''
        );
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            role TEXT NOT NULL CHECK (role IN ('Mahasiswa', 'Mitra Kantin')),
            phone_number TEXT NOT NULL DEFAULT '',
            profile_image TEXT DEFAULT NULL,
            auth_provider TEXT NOT NULL CHECK (auth_provider IN ('SSO UI', 'Google')),
            provider_user_id TEXT NOT NULL,
            canteen_id INTEGER DEFAULT NULL,
            created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        INSERT INTO users (name, email, role, phone_number, auth_provider, provider_user_id)
        VALUES ('Legacy Student', 'legacy@ui.ac.id', 'Mahasiswa', '081200001111', 'SSO UI', 'sso-legacy');
        """
    )
    conn.commit()
    conn.close()

    class LegacyTestConfig(TestConfig):
        DATABASE_PATH = str(db_file)
        UPLOAD_FOLDER = str(tmp_path / "uploads")

    application = create_app(config_class=LegacyTestConfig, init_database=True)
    ensure_demo_admin_and_logs(application)

    verify_conn = sqlite3.connect(db_file)
    verify_conn.row_factory = sqlite3.Row
    legacy_user = verify_conn.execute("SELECT * FROM users WHERE email = 'legacy@ui.ac.id'").fetchone()
    admin_user = verify_conn.execute("SELECT * FROM users WHERE role = 'Admin'").fetchone()
    log_count = verify_conn.execute("SELECT COUNT(*) AS cnt FROM activity_logs").fetchone()["cnt"]
    verify_conn.close()

    assert legacy_user is not None
    assert legacy_user["is_active"] == 1
    assert admin_user is not None
    assert admin_user["email"] == "admin@pringku.ui.ac.id"
    assert log_count >= 1
