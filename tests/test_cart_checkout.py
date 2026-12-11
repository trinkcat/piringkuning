"""Pengujian Keranjang, Validasi Stok, Checkout Atomik, dan Pembayaran (PRD §17.3 & §17.5)."""

from tests.conftest import login_as_student


def test_cart_add_update_remove_and_checkout_creates_separate_orders(client, db_conn):
    login_as_student(client, db_conn)

    f1 = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Nasi Merah Ayam'").fetchone()
    f2 = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Jus Alpukat'").fetchone()
    orig_stock_1 = f1["stock"]
    orig_stock_2 = f2["stock"]

    # Tambah 2 item berbeda
    r1 = client.post("/api/cart/add", json={"food_id": f1["food_id"], "quantity": 2})
    assert r1.status_code == 200
    r2 = client.post("/api/cart/add", json={"food_id": f2["food_id"], "quantity": 1})
    assert r2.status_code == 200
    cart = r2.get_json()["cart"]
    assert cart["total_portions"] == 3
    assert cart["total_price"] == f1["price"] * 2 + f2["price"]

    # Gagal tambah jika melebihi stok
    too_many = client.post("/api/cart/update", json={"food_id": f1["food_id"], "quantity": orig_stock_1 + 5})
    assert too_many.status_code == 400

    # Gagal checkout jika metode pembayaran kosong
    bad_pay = client.post("/api/checkout", json={"pickup_slot": "10.00 - 12.00", "payment_method": ""})
    assert bad_pay.status_code == 400

    # Checkout QRIS berhasil: 2 item -> 2 pesanan terpisah, paid=True, stok berkurang, keranjang kosong
    ok = client.post(
        "/api/checkout",
        json={"pickup_slot": "10.00 - 12.00", "payment_method": "QRIS"},
    )
    assert ok.status_code == 201
    payload = ok.get_json()
    assert len(payload["orders"]) == 2
    assert all(o["paid"] is True and o["status"] == "Waiting" for o in payload["orders"])
    assert payload["cart_count"] == 0

    # Verifikasi stok berkurang secara konsisten
    new_f1 = db_conn.execute("SELECT stock FROM foods WHERE food_id = ?", (f1["food_id"],)).fetchone()["stock"]
    new_f2 = db_conn.execute("SELECT stock FROM foods WHERE food_id = ?", (f2["food_id"],)).fetchone()["stock"]
    assert new_f1 == orig_stock_1 - 2
    assert new_f2 == orig_stock_2 - 1


def test_checkout_rejected_atomically_when_stock_changes_before_checkout(client, db_conn):
    login_as_student(client, db_conn)

    f1 = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Nasi Merah Ayam'").fetchone()
    f2 = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Roti Bakar Sastra'").fetchone()

    client.post("/api/cart/add", json={"food_id": f1["food_id"], "quantity": 2})
    client.post("/api/cart/add", json={"food_id": f2["food_id"], "quantity": 2})

    # Simulasikan stok f2 berkurang di belakang layar menjadi 1 sebelum checkout
    db_conn.execute("UPDATE foods SET stock = 1 WHERE food_id = ?", (f2["food_id"],))
    db_conn.commit()

    orig_f1_stock = f1["stock"]
    resp = client.post(
        "/api/checkout",
        json={"pickup_slot": "12.00 - 14.00", "payment_method": "Tunai"},
    )
    assert resp.status_code == 409

    # Pastikan stok f1 TIDAK terpotong sebagian (transaksi rollback penuh)
    still_f1_stock = db_conn.execute("SELECT stock FROM foods WHERE food_id = ?", (f1["food_id"],)).fetchone()["stock"]
    assert still_f1_stock == orig_f1_stock


def test_cash_checkout_starts_unpaid_and_price_snapshot_is_preserved(client, db_conn):
    login_as_student(client, db_conn)
    f = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Mie Ayam Sejiwa'").fetchone()
    orig_price = f["price"]

    resp = client.post(
        "/api/checkout",
        json={
            "mode": "direct",
            "food_id": f["food_id"],
            "quantity": 1,
            "pickup_slot": "14.00 - 16.00",
            "payment_method": "Tunai",
        },
    )
    assert resp.status_code == 201
    order = resp.get_json()["orders"][0]
    assert order["paid"] is False
    assert order["payment_method"] == "Tunai"

    # Ubah harga makanan di database — harga pesanan lama tidak boleh berubah (§11.4 & §16.10)
    db_conn.execute("UPDATE foods SET price = ? WHERE food_id = ?", (orig_price + 5000, f["food_id"]))
    db_conn.commit()

    detail = client.get(f"/api/orders/{order['order_id']}").get_json()["order"]
    assert detail["unit_price"] == orig_price
    assert detail["total_price"] == orig_price
