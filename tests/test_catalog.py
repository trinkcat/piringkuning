"""Pengujian Katalog, Pencarian, Penyaringan, Pengurutan, dan Status Stok (PRD §17.2)."""

from tests.conftest import login_as_student


def test_search_by_food_name_and_canteen(client, db_conn):
    login_as_student(client, db_conn)

    r1 = client.get("/api/foods?q=ayam").get_json()
    assert r1["count"] >= 4
    assert all("ayam" in f["food_name"].lower() or "ayam" in f["canteen_name"].lower() for f in r1["foods"])

    r2 = client.get("/api/foods?q=Takor").get_json()
    assert r2["count"] >= 2
    assert all("takor" in f["location_label"].lower() for f in r2["foods"])


def test_combined_filters_and_price_boundaries(client, db_conn):
    login_as_student(client, db_conn)

    kansas = db_conn.execute("SELECT canteen_id FROM kantins WHERE location_label = 'Kansas'").fetchone()

    # Kombinasi kategori + kantin + harga + ketersediaan
    res = client.get(
        f"/api/foods?category=Makanan%20Berat&canteen_id={kansas['canteen_id']}&price_range=10k_20k&availability=Tersedia"
    ).get_json()
    assert res["count"] >= 1
    for item in res["foods"]:
        assert item["category"] == "Makanan"
        assert item["canteen_id"] == kansas["canteen_id"]
        assert 10000 <= item["price"] <= 20000
        assert item["stock"] > 5
        assert item["stock_status"]["label"] == "Tersedia"

    # Uji batas harga < 5000 dan > 20000
    under5k = client.get("/api/foods?price_range=under_5k").get_json()
    assert under5k["count"] >= 1
    assert all(f["price"] < 5000 for f in under5k["foods"])

    above20k = client.get("/api/foods?price_range=above_20k").get_json()
    assert above20k["count"] >= 1
    assert all(f["price"] > 20000 for f in above20k["foods"])


def test_stock_status_rules_and_out_of_stock_blocked(client, db_conn):
    login_as_student(client, db_conn)

    out_items = client.get("/api/foods?availability=Habis").get_json()["foods"]
    assert len(out_items) >= 1
    out_food = out_items[0]
    assert out_food["stock"] == 0
    assert out_food["stock_status"]["label"] == "Habis"

    # Stok 0 tidak dapat dimasukkan ke keranjang
    add_resp = client.post("/api/cart/add", json={"food_id": out_food["food_id"], "quantity": 1})
    assert add_resp.status_code == 400

    # Stok 1..5 -> Stok Terbatas
    limited_items = client.get("/api/foods?availability=Stok%20Terbatas").get_json()["foods"]
    assert len(limited_items) >= 1
    assert all(1 <= f["stock"] <= 5 and f["stock_status"]["label"] == "Stok Terbatas" for f in limited_items)


def test_sorting_options(client, db_conn):
    login_as_student(client, db_conn)

    asc = client.get("/api/foods?sort_by=price_asc").get_json()["foods"]
    assert [f["price"] for f in asc] == sorted(f["price"] for f in asc)

    desc = client.get("/api/foods?sort_by=price_desc").get_json()["foods"]
    assert [f["price"] for f in desc] == sorted((f["price"] for f in desc), reverse=True)

    az = client.get("/api/foods?sort_by=name_asc").get_json()["foods"]
    assert [f["food_name"].lower() for f in az] == sorted(f["food_name"].lower() for f in az)
