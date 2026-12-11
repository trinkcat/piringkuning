"""
Data dummy awal untuk pengujian lokal (terpisah dari logika produksi — PRD §16.4 & §16.16).

Dapat dijalankan secara manual untuk mereset/mengisi ulang data demo:
    python3 seed_data.py
"""

import sqlite3
from datetime import datetime, timedelta


def _get_canteen_id(conn, location_label):
    row = conn.execute(
        "SELECT canteen_id FROM kantins WHERE location_label = ?",
        (location_label,),
    ).fetchone()
    return row["canteen_id"] if row else None


def seed_demo_data_if_empty(app):
    """Mengisi data dummy awal HANYA jika tabel users masih kosong."""
    conn = sqlite3.connect(app.config["DATABASE_PATH"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    user_count = conn.execute("SELECT COUNT(*) AS cnt FROM users").fetchone()["cnt"]
    if user_count > 0:
        conn.close()
        return False

    c_kansas = _get_canteen_id(conn, "Kansas")
    c_kanmer = _get_canteen_id(conn, "Kanmer")
    c_takor = _get_canteen_id(conn, "Takor")
    c_kanjiw = _get_canteen_id(conn, "Kanjiw")
    c_kafe = _get_canteen_id(conn, "KaFe")
    c_kantek = _get_canteen_id(conn, "Kantek")

    # 1. Akun Demo Mahasiswa, Mitra Kantin, & Admin
    demo_users = [
        ("PringKu Student", "student@ui.ac.id", "Mahasiswa", "081234567890", "SSO UI", "sso-student-01", None),
        ("Amanda Putri", "amanda@ui.ac.id", "Mahasiswa", "081298765432", "SSO UI", "sso-student-02", None),
        ("Ayam Mas Roni", "masroni@gmail.com", "Mitra Kantin", "081311223344", "Google", "google-mitra-01", c_kansas),
        ("Warung Bu Sari", "busari@gmail.com", "Mitra Kantin", "081355667788", "Google", "google-mitra-02", c_kanmer),
        ("Kedai Takor", "takor@gmail.com", "Mitra Kantin", "081399887766", "Google", "google-mitra-03", c_takor),
        ("Kantin Sejiwa", "sejiwa@gmail.com", "Mitra Kantin", "081377665544", "Google", "google-mitra-04", c_kanjiw),
        ("Admin PringKu", "admin@pringku.ui.ac.id", "Admin", "081100001111", "Internal", "admin-01", None),
    ]
    for name, email, role, phone, provider, pid, cid in demo_users:
        conn.execute(
            """
            INSERT INTO users (name, email, role, phone_number, auth_provider, provider_user_id, canteen_id, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """,
            (name, email, role, phone, provider, pid, cid),
        )

    u_student1 = conn.execute("SELECT user_id FROM users WHERE email = 'student@ui.ac.id'").fetchone()["user_id"]
    u_student2 = conn.execute("SELECT user_id FROM users WHERE email = 'amanda@ui.ac.id'").fetchone()["user_id"]
    u_mitra_kansas = conn.execute("SELECT user_id FROM users WHERE email = 'masroni@gmail.com'").fetchone()["user_id"]
    u_mitra_kanmer = conn.execute("SELECT user_id FROM users WHERE email = 'busari@gmail.com'").fetchone()["user_id"]
    u_mitra_takor = conn.execute("SELECT user_id FROM users WHERE email = 'takor@gmail.com'").fetchone()["user_id"]
    u_mitra_kanjiw = conn.execute("SELECT user_id FROM users WHERE email = 'sejiwa@gmail.com'").fetchone()["user_id"]
    u_admin = conn.execute("SELECT user_id FROM users WHERE email = 'admin@pringku.ui.ac.id'").fetchone()["user_id"]

    # 2. Katalog Makanan Awal (menyerupai tangkapan layar PRD)
    demo_foods = [
        # Kansas (Ayam Mas Roni)
        (c_kansas, u_mitra_kansas, "Nasi Ayam Bakar Kansas", 14000, 8, "Makanan"),
        (c_kansas, u_mitra_kansas, "Nasi Ayam Geprek Mas Roni", 13000, 5, "Makanan"),
        (c_kansas, u_mitra_kansas, "Roti Bakar Sastra", 7000, 3, "Camilan"),
        (c_kansas, u_mitra_kansas, "Es Jeruk Peras Kansas", 4500, 12, "Minuman"),
        (c_kansas, u_mitra_kansas, "Risoles Mayo (Isi 2)", 6000, 0, "Camilan"),  # Habis
        # Kanmer (Warung Bu Sari)
        (c_kanmer, u_mitra_kanmer, "Nasi Merah Ayam", 15000, 7, "Makanan"),
        (c_kanmer, u_mitra_kanmer, "Jus Alpukat", 13000, 5, "Minuman"),
        # Kanjiw (Kantin Sejiwa)
        (c_kanjiw, u_mitra_kanjiw, "Mie Ayam Sejiwa", 12000, 4, "Makanan"),
        (c_kanjiw, u_mitra_kanjiw, "Es Teh Jumbo", 4000, 15, "Minuman"),
        # Takor (Kedai Takor)
        (c_takor, u_mitra_takor, "Nasi Padang Takor", 15000, 8, "Makanan"),
        (c_takor, u_mitra_takor, "Ayam Geprek Takor", 13000, 5, "Makanan"),
        # KaFe & Kantek (untuk variasi filter kantin)
        (c_kafe, u_mitra_kanmer, "Nasi Kuning KaFe", 12000, 6, "Makanan"),
        (c_kantek, u_mitra_takor, "Pecel Lele Kantek", 22000, 4, "Makanan"),
    ]
    for cid, uid, fname, price, stock, cat in demo_foods:
        conn.execute(
            """
            INSERT INTO foods (canteen_id, created_by, food_name, price, stock, category)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (cid, uid, fname, price, stock, cat),
        )

    def get_food(name):
        return conn.execute("SELECT * FROM foods WHERE food_name = ?", (name,)).fetchone()

    f_ayam_kansas = get_food("Nasi Ayam Bakar Kansas")
    f_geprek_roni = get_food("Nasi Ayam Geprek Mas Roni")
    f_roti = get_food("Roti Bakar Sastra")
    f_es_jeruk = get_food("Es Jeruk Peras Kansas")
    f_nasi_merah = get_food("Nasi Merah Ayam")

    # 3. Contoh Pesanan pada berbagai status & hari (untuk dasbor, pesanan, dan laporan 7/30 hari)
    now = datetime.now()

    def ts(days_ago=0, hours_ago=0):
        return (now - timedelta(days=days_ago, hours=hours_ago)).strftime("%Y-%m-%d %H:%M:%S")

    demo_orders = [
        # Pesanan aktif hari ini di Kansas (Mitra 1: Ayam Mas Roni)
        ("TRX-0001", u_student1, f_ayam_kansas, 1, "10.00 - 12.00", "QRIS", 1, "Waiting", ts(0, 1)),
        ("TRX-0002", u_student2, f_geprek_roni, 2, "12.00 - 14.00", "Tunai", 0, "Waiting", ts(0, 2)),
        ("TRX-0003", u_student1, f_roti, 1, "12.00 - 14.00", "QRIS", 1, "Confirmed", ts(0, 3)),
        ("TRX-0004", u_student2, f_ayam_kansas, 1, "14.00 - 16.00", "Tunai", 1, "Preparing", ts(0, 4)),
        ("TRX-0005", u_student1, f_geprek_roni, 1, "14.00 - 16.00", "QRIS", 1, "Ready", ts(0, 5)),
        ("TRX-0006", u_student2, f_roti, 1, "10.00 - 12.00", "Tunai", 0, "Cancelled", ts(0, 6)),
        # Pesanan Completed hari ini & minggu ini (menghidupkan Laporan 7 Hari & 30 Hari)
        ("TRX-0007", u_student1, f_geprek_roni, 2, "10.00 - 12.00", "QRIS", 1, "Completed", ts(0, 1)),
        ("TRX-0008", u_student2, f_ayam_kansas, 3, "12.00 - 14.00", "QRIS", 1, "Completed", ts(1, 2)),
        ("TRX-0009", u_student1, f_geprek_roni, 2, "14.00 - 16.00", "Tunai", 1, "Completed", ts(2, 1)),
        ("TRX-0010", u_student2, f_es_jeruk, 4, "12.00 - 14.00", "QRIS", 1, "Completed", ts(3, 3)),
        ("TRX-0011", u_student1, f_ayam_kansas, 2, "10.00 - 12.00", "QRIS", 1, "Completed", ts(5, 1)),
        ("TRX-0012", u_student2, f_geprek_roni, 3, "16.00 - 18.00", "QRIS", 1, "Completed", ts(12, 2)),
        ("TRX-0013", u_student1, f_roti, 3, "14.00 - 16.00", "Tunai", 1, "Completed", ts(20, 1)),
        # Pesanan di Kanmer (Mitra 2: Warung Bu Sari) untuk menguji isolasi antar mitra
        ("TRX-0014", u_student1, f_nasi_merah, 1, "10.00 - 12.00", "QRIS", 1, "Waiting", ts(0, 1)),
        ("TRX-0015", u_student2, f_nasi_merah, 2, "12.00 - 14.00", "QRIS", 1, "Completed", ts(1, 1)),
    ]

    for oid, uid, food, qty, slot, pay_method, paid, status, created in demo_orders:
        conn.execute(
            """
            INSERT INTO orders (
                order_id, user_id, food_id, food_name_snapshot, canteen_id,
                quantity, unit_price, total_price, pickup_slot,
                payment_method, paid, status, created_at, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                oid,
                uid,
                food["food_id"],
                food["food_name"],
                food["canteen_id"],
                qty,
                food["price"],
                food["price"] * qty,
                slot,
                pay_method,
                paid,
                status,
                created,
                created,
            ),
        )

    # 4. Contoh Notifikasi Awal (berkaitan dengan transaksi di atas)
    demo_notifs = [
        (u_student1, "TRX-0003", "Pesanan Dikonfirmasi", "Pesanan #TRX-0003 (Roti Bakar Sastra) di Kansas telah dikonfirmasi oleh mitra.", "order_confirmed"),
        (u_student1, "TRX-0005", "Pesanan Siap Diambil", "Makanan #TRX-0005 (Nasi Ayam Geprek Mas Roni) di Kansas sudah siap. Silakan ambil sekarang!", "order_ready"),
        (u_student1, None, "Promo Hari Ini", "Cek pilihan makanan surplus sore ini di kantin kampus sebelum kehabisan!", "promo"),
        (u_mitra_kansas, "TRX-0001", "Pesanan Baru Diterima", "PringKu Student memesan Nasi Ayam Bakar Kansas (1x) · Ambil 10.00 - 12.00 WIB.", "order_new"),
        (u_mitra_kansas, "TRX-0002", "Pesanan Baru Diterima", "Amanda Putri memesan Nasi Ayam Geprek Mas Roni (2x) · Ambil 12.00 - 14.00 WIB.", "order_new"),
        (u_mitra_kanmer, "TRX-0014", "Pesanan Baru Diterima", "PringKu Student memesan Nasi Merah Ayam (1x) · Ambil 10.00 - 12.00 WIB.", "order_new"),
    ]
    for uid, oid, title, msg, ntype in demo_notifs:
        conn.execute(
            """
            INSERT INTO notifications (user_id, order_id, title, message, notification_type, is_read)
            VALUES (?, ?, ?, ?, ?, 0)
            """,
            (uid, oid, title, msg, ntype),
        )

    # 5. Contoh Log Aktivitas Sistem Awal (untuk Dasbor Admin)
    demo_logs = [
        (u_admin, "Admin PringKu", "Admin", "SYSTEM_INIT", "system", "system", "init", "Inisialisasi data sistem PringKu (16 kantin referensi dan akun awal).", "127.0.0.1", ts(2, 4)),
        (u_mitra_kansas, "Ayam Mas Roni", "Mitra Kantin", "FOOD_CREATED", "menu", "food", str(f_ayam_kansas["food_id"]), "Menambahkan menu Nasi Ayam Bakar Kansas (Rp 14.000 · 8 porsi) di Kansas.", "127.0.0.1", ts(1, 5)),
        (u_mitra_kanmer, "Warung Bu Sari", "Mitra Kantin", "FOOD_CREATED", "menu", "food", str(f_nasi_merah["food_id"]), "Menambahkan menu Nasi Merah Ayam (Rp 15.000 · 7 porsi) di Kanmer.", "127.0.0.1", ts(1, 3)),
        (u_student2, "Amanda Putri", "Mahasiswa", "ORDER_CREATED", "order", "order", "TRX-0008", "Membuat pesanan #TRX-0008 (Nasi Ayam Bakar Kansas 3x · QRIS).", "127.0.0.1", ts(1, 2)),
        (u_student1, "PringKu Student", "Mahasiswa", "LOGIN", "auth", "user", str(u_student1), "Masuk ke sistem melalui SSO UI.", "127.0.0.1", ts(0, 5)),
        (u_student1, "PringKu Student", "Mahasiswa", "ORDER_CREATED", "order", "order", "TRX-0005", "Membuat pesanan #TRX-0005 (Nasi Ayam Geprek Mas Roni 1x · QRIS).", "127.0.0.1", ts(0, 5)),
        (u_mitra_kansas, "Ayam Mas Roni", "Mitra Kantin", "ORDER_STATUS_UPDATED", "order", "order", "TRX-0005", "Memperbarui status pesanan #TRX-0005 menjadi Siap Diambil.", "127.0.0.1", ts(0, 4)),
        (u_student2, "Amanda Putri", "Mahasiswa", "ORDER_CANCELLED", "order", "order", "TRX-0006", "Membatalkan pesanan #TRX-0006 (Roti Bakar Sastra 1x). Stok dikembalikan.", "127.0.0.1", ts(0, 3)),
        (u_student1, "PringKu Student", "Mahasiswa", "ORDER_CREATED", "order", "order", "TRX-0001", "Membuat pesanan #TRX-0001 (Nasi Ayam Bakar Kansas 1x · QRIS).", "127.0.0.1", ts(0, 1)),
    ]
    for actor_id, actor_name, actor_role, action, cat, ttype, tid, desc, ip, created in demo_logs:
        conn.execute(
            """
            INSERT INTO activity_logs (
                actor_id, actor_name, actor_role, action, category,
                target_type, target_id, description, ip_address, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (actor_id, actor_name, actor_role, action, cat, ttype, tid, desc, ip, created),
        )

    conn.commit()
    conn.close()
    return True


def ensure_demo_admin_and_logs(app):
    """
    Memastikan basis data lokal lama yang sudah terisi tetap memiliki akun Admin demo
    dan log aktivitas awal ketika DEMO_MODE aktif.
    """
    conn = sqlite3.connect(app.config["DATABASE_PATH"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    admin_row = conn.execute("SELECT user_id FROM users WHERE role = 'Admin' LIMIT 1").fetchone()
    if admin_row is None:
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO users (
                name, email, role, phone_number, auth_provider, provider_user_id, canteen_id, is_active
            )
            VALUES ('Admin PringKu', 'admin@pringku.ui.ac.id', 'Admin', '081100001111', 'Internal', 'admin-01', NULL, 1)
            """
        )
        admin_id = cur.lastrowid
    else:
        admin_id = admin_row["user_id"]

    log_count = conn.execute("SELECT COUNT(*) AS cnt FROM activity_logs").fetchone()["cnt"]
    if log_count == 0:
        conn.execute(
            """
            INSERT INTO activity_logs (
                actor_id, actor_name, actor_role, action, category,
                target_type, target_id, description, ip_address
            )
            VALUES (?, 'Admin PringKu', 'Admin', 'SYSTEM_INIT', 'system', 'system', 'admin_dashboard',
                    'Fitur Dasbor Admin dan pencatatan log aktivitas sistem diaktifkan.', '127.0.0.1')
            """,
            (admin_id,),
        )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    from pringku import create_app

    app = create_app()
    seeded = seed_demo_data_if_empty(app)
    ensure_demo_admin_and_logs(app)
    if seeded:
        print("Data demo awal PringKu berhasil dibuat.")
    else:
        print("Basis data sudah berisi data. Akun Admin demo dipastikan tersedia.")
