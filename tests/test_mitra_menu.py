"""Pengujian Tambah Makanan, Edit, Hapus, Stok, dan Isolasi Menu Mitra (PRD FR-34 s/d FR-36)."""

import io
from tests.conftest import login_as_mitra, make_test_png_bytes


def test_mitra_add_edit_stock_and_delete_food(client, db_conn):
    login_as_mitra(client, db_conn, "masroni@gmail.com")

    # 1. Validasi gagal untuk harga <= 0 dan file bukan gambar
    bad_resp = client.post(
        "/mitra/tambah-makanan",
        data={
            "food_name": "Soto Ayam",
            "stock": "-1",
            "price": "0",
            "category": "Makanan",
            "food_image": (io.BytesIO(b"bukan-gambar"), "evil.png"),
        },
        content_type="multipart/form-data",
    )
    assert bad_resp.status_code == 400

    # 2. Tambah makanan valid dengan foto PNG asli
    ok_resp = client.post(
        "/mitra/tambah-makanan",
        data={
            "food_name": "Nasi Uduk Spesial",
            "stock": "6",
            "price": "11000",
            "category": "Makanan",
            "food_image": (make_test_png_bytes(), "uduk.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert ok_resp.status_code == 302

    food = db_conn.execute("SELECT * FROM foods WHERE food_name = 'Nasi Uduk Spesial'").fetchone()
    assert food is not None
    assert food["image_path"].startswith("uploads/foods/")

    # 3. Update stok cepat (-1 -> 5 -> Stok Terbatas)
    stk = client.post(f"/api/mitra/foods/{food['food_id']}/stock", json={"delta": -1})
    assert stk.status_code == 200
    assert stk.get_json()["food"]["stock"] == 5
    assert stk.get_json()["food"]["stock_status"]["label"] == "Stok Terbatas"

    # Stok tidak boleh negatif
    neg = client.post(f"/api/mitra/foods/{food['food_id']}/stock", json={"stock": -3})
    assert neg.status_code == 400

    # 4. Edit menu
    edit = client.post(
        f"/api/mitra/foods/{food['food_id']}/edit",
        json={"food_name": "Nasi Uduk Komplit", "price": 12500, "stock": 0, "category": "Makanan"},
    )
    assert edit.status_code == 200
    assert edit.get_json()["food"]["food_name"] == "Nasi Uduk Komplit"
    assert edit.get_json()["food"]["stock_status"]["label"] == "Habis"

    # 5. Hapus menu
    dele = client.post(f"/api/mitra/foods/{food['food_id']}/delete")
    assert dele.status_code == 200
    assert db_conn.execute("SELECT * FROM foods WHERE food_id = ?", (food["food_id"],)).fetchone() is None


def test_mitra_cannot_edit_or_delete_other_canteen_food(client, db_conn):
    login_as_mitra(client, db_conn, "busari@gmail.com")  # Kanmer
    kansas_food = db_conn.execute("SELECT food_id FROM foods WHERE food_name = 'Nasi Ayam Bakar Kansas'").fetchone()

    assert client.post(f"/api/mitra/foods/{kansas_food['food_id']}/stock", json={"delta": 1}).status_code == 404
    assert client.post(f"/api/mitra/foods/{kansas_food['food_id']}/delete").status_code == 404
