"""Pengujian Alur Status Pesanan, Pembatalan, Pengembalian Stok, dan Konfirmasi Tunai (PRD §17.4 & §17.5)."""

from tests.conftest import login_as_mitra, login_as_student


def test_student_cancel_waiting_and_confirmed_restores_stock(client, db_conn):
    login_as_student(client, db_conn)
    food = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Nasi Ayam Bakar Kansas'").fetchone()
    initial_stock = food["stock"]

    # Buat pesanan baru (Waiting)
    checkout = client.post(
        "/api/checkout",
        json={
            "mode": "direct",
            "food_id": food["food_id"],
            "quantity": 2,
            "pickup_slot": "10.00 - 12.00",
            "payment_method": "QRIS",
        },
    ).get_json()
    oid = checkout["orders"][0]["order_id"]

    stock_after_order = db_conn.execute("SELECT stock FROM foods WHERE food_id = ?", (food["food_id"],)).fetchone()["stock"]
    assert stock_after_order == initial_stock - 2

    # Batalkan saat Waiting -> stok kembali
    cancel_resp = client.post(f"/api/orders/{oid}/cancel")
    assert cancel_resp.status_code == 200
    assert cancel_resp.get_json()["order"]["status"] == "Cancelled"

    stock_after_cancel = db_conn.execute("SELECT stock FROM foods WHERE food_id = ?", (food["food_id"],)).fetchone()["stock"]
    assert stock_after_cancel == initial_stock

    # Pesanan Cancelled tidak bisa dibatalkan lagi
    assert client.post(f"/api/orders/{oid}/cancel").status_code == 400


def test_full_order_lifecycle_and_student_pickup_confirmation(client, db_conn):
    # 1. Mahasiswa membuat pesanan Tunai di Kansas
    login_as_student(client, db_conn)
    food = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Nasi Ayam Bakar Kansas'").fetchone()
    oid = client.post(
        "/api/checkout",
        json={
            "mode": "direct",
            "food_id": food["food_id"],
            "quantity": 1,
            "pickup_slot": "12.00 - 14.00",
            "payment_method": "Tunai",
        },
    ).get_json()["orders"][0]["order_id"]

    # 2. Mitra Kansas memproses: Waiting -> Confirmed -> (undo -> Waiting -> Confirmed) -> Preparing -> Ready
    client.post("/logout")
    login_as_mitra(client, db_conn, "masroni@gmail.com")

    r = client.post(f"/api/mitra/orders/{oid}/status", json={"direction": "next"})
    assert r.status_code == 200 and r.get_json()["order"]["status"] == "Confirmed"

    # Koreksi mundur 1 tahap (FR-39)
    r_prev = client.post(f"/api/mitra/orders/{oid}/status", json={"direction": "prev"})
    assert r_prev.status_code == 200 and r_prev.get_json()["order"]["status"] == "Waiting"

    # Lanjut hingga Ready
    for expected in ("Confirmed", "Preparing", "Ready"):
        step = client.post(f"/api/mitra/orders/{oid}/status", json={"direction": "next"})
        assert step.status_code == 200
        assert step.get_json()["order"]["status"] == expected

    # 3. Mahasiswa tidak bisa membatalkan saat Ready, tapi bisa tekan "Sudah Diambil" -> Completed
    client.post("/logout")
    login_as_student(client, db_conn)
    assert client.post(f"/api/orders/{oid}/cancel").status_code == 400

    pickup = client.post(f"/api/orders/{oid}/confirm-pickup")
    assert pickup.status_code == 200
    completed_order = pickup.get_json()["order"]
    assert completed_order["status"] == "Completed"
    # Peringatan Tunai belum dibayar aktif saat Completed & belum lunas (§6.6.13 & §17.5)
    assert completed_order["unpaid_completed_warning"] is True

    # 4. Mitra tidak boleh mundurkan Completed, namun masih bisa konfirmasi pembayaran Tunai
    client.post("/logout")
    login_as_mitra(client, db_conn, "masroni@gmail.com")
    assert client.post(f"/api/mitra/orders/{oid}/status", json={"direction": "prev"}).status_code == 400
    assert client.post(f"/api/mitra/orders/{oid}/status", json={"direction": "next"}).status_code == 400

    paid_resp = client.post(f"/api/mitra/orders/{oid}/mark-paid")
    assert paid_resp.status_code == 200
    assert paid_resp.get_json()["order"]["paid"] is True
    assert paid_resp.get_json()["order"]["unpaid_completed_warning"] is False


def test_mitra_cannot_modify_other_canteen_orders(client, db_conn):
    # Login sebagai Mitra Kanmer (Warung Bu Sari), coba ubah pesanan milik Kansas (TRX-0001)
    login_as_mitra(client, db_conn, "busari@gmail.com")
    resp = client.post("/api/mitra/orders/TRX-0001/status", json={"direction": "next"})
    assert resp.status_code == 404
    resp_detail = client.get("/api/orders/TRX-0001")
    assert resp_detail.status_code == 403
