"""
Layanan Katalog Makanan & Pengelolaan Menu Mitra (PRD FR-10 s/d FR-16, FR-34 s/d FR-36).
"""

from pringku.db import get_db
from pringku.helpers import delete_uploaded_image, format_rupiah, get_stock_status
from pringku.services.activity_log_service import log_activity


def _enrich_food(row):
    """Menambahkan field turunan (status stok, format harga) ke dict makanan."""
    item = dict(row)
    stock_info = get_stock_status(item["stock"])
    item["stock_status"] = stock_info
    item["price_formatted"] = format_rupiah(item["price"])
    return item


def list_canteens():
    """Mengambil daftar lengkap 16 lokasi kantin referensi (PRD §4.1)."""
    db = get_db()
    rows = db.execute("SELECT * FROM kantins ORDER BY canteen_id ASC").fetchall()
    return [dict(r) for r in rows]


def get_food_by_id(food_id):
    """Mengambil detail satu makanan beserta info kantinnya."""
    db = get_db()
    row = db.execute(
        """
        SELECT f.*, k.canteen_name, k.location_label
        FROM foods f
        JOIN kantins k ON k.canteen_id = f.canteen_id
        WHERE f.food_id = ?
        """,
        (food_id,),
    ).fetchone()
    return _enrich_food(row) if row else None


def list_foods(
    query="",
    category="",
    canteen_id="",
    price_range="",
    availability="",
    sort_by="recommended",
    owner_canteen_id=None,
    limit=None,
):
    """
    Mengambil daftar makanan dengan pencarian, penyaringan, dan pengurutan.
    Semua filter dapat dikombinasikan bersamaan (PRD §17.2).
    """
    db = get_db()
    conditions = []
    params = []

    if owner_canteen_id is not None:
        conditions.append("f.canteen_id = ?")
        params.append(int(owner_canteen_id))

    q = (query or "").strip()
    if q:
        like_q = f"%{q}%"
        conditions.append(
            "(LOWER(f.food_name) LIKE LOWER(?) OR LOWER(k.canteen_name) LIKE LOWER(?) OR LOWER(k.location_label) LIKE LOWER(?))"
        )
        params.extend([like_q, like_q, like_q])

    # Terima baik "Makanan" (dashboard) maupun "Makanan Berat" (dropdown Jelajahi)
    cat = (category or "").strip()
    if cat and cat not in ("Semua", "Jenis Makanan"):
        mapped_cat = "Makanan" if cat == "Makanan Berat" else cat
        conditions.append("f.category = ?")
        params.append(mapped_cat)

    if canteen_id and str(canteen_id) not in ("all", "Semua Kantin"):
        try:
            conditions.append("f.canteen_id = ?")
            params.append(int(canteen_id))
        except ValueError:
            pass

    # Batas rentang harga tidak tumpang tindih (PRD FR-14)
    pr = (price_range or "").strip()
    if pr == "under_5k":
        conditions.append("f.price < 5000")
    elif pr == "5k_10k":
        conditions.append("f.price >= 5000 AND f.price < 10000")
    elif pr == "10k_20k":
        conditions.append("f.price >= 10000 AND f.price <= 20000")
    elif pr == "above_20k":
        conditions.append("f.price > 20000")

    # Ketersediaan diturunkan dari jumlah stok (PRD §6.2)
    av = (availability or "").strip()
    if av == "Tersedia":
        conditions.append("f.stock > 5")
    elif av == "Stok Terbatas":
        conditions.append("f.stock >= 1 AND f.stock <= 5")
    elif av == "Habis":
        conditions.append("f.stock = 0")

    where_sql = f"WHERE {' AND '.join(conditions)}" if conditions else ""

    # Pengurutan (PRD FR-15)
    order_map = {
        "recommended": "CASE WHEN f.stock > 0 THEN 0 ELSE 1 END ASC, popularity DESC, f.stock DESC, f.food_id ASC",
        "price_asc": "f.price ASC, f.food_name ASC",
        "price_desc": "f.price DESC, f.food_name ASC",
        "name_asc": "LOWER(f.food_name) ASC",
    }
    order_sql = order_map.get(sort_by, order_map["recommended"])

    limit_sql = f"LIMIT {int(limit)}" if limit else ""

    sql = f"""
        SELECT
            f.*,
            k.canteen_name,
            k.location_label,
            COALESCE(
                (SELECT SUM(o.quantity) FROM orders o WHERE o.food_id = f.food_id AND o.status != 'Cancelled'),
                0
            ) AS popularity
        FROM foods f
        JOIN kantins k ON k.canteen_id = f.canteen_id
        {where_sql}
        ORDER BY {order_sql}
        {limit_sql}
    """
    rows = db.execute(sql, params).fetchall()
    return [_enrich_food(r) for r in rows]


def get_student_smart_recommendation(user_id):
    """
    Menghasilkan teks Rekomendasi Pintar sederhana berbasis riwayat pesanan / popularitas
    (tanpa model AI sungguhan, sesuai PRD FR-27 & §16.14).
    """
    db = get_db()
    last_order = db.execute(
        """
        SELECT o.food_name_snapshot, k.location_label
        FROM orders o
        JOIN kantins k ON k.canteen_id = o.canteen_id
        WHERE o.user_id = ?
        ORDER BY o.created_at DESC
        LIMIT 1
        """,
        (user_id,),
    ).fetchone()

    top_available = list_foods(availability="", sort_by="recommended", limit=5)
    available_only = [f for f in top_available if f["stock"] > 0]

    if last_order:
        headline = f"Berdasarkan riwayat pesananmu ({last_order['food_name_snapshot']} di {last_order['location_label']}), "
        if available_only:
            headline += f"coba lihat {available_only[0]['food_name']} yang masih tersedia hari ini!"
        else:
            headline += "kami terus memperbarui pilihan hemat di kantin UI."
    else:
        if available_only:
            headline = (
                f"Menu terpopuler yang masih tersedia saat ini adalah {available_only[0]['food_name']} "
                f"({available_only[0]['price_formatted']}) di {available_only[0]['location_label']}."
            )
        else:
            headline = "Belum ada makanan tersedia saat ini. Cek kembali nanti!"

    return {
        "message": headline,
        "carousel_items": available_only[:5],
    }


def create_food(canteen_id, created_by, food_name, price, stock, category, image_path=None):
    """Menambahkan makanan baru milik Mitra Kantin (PRD FR-34)."""
    db = get_db()
    cur = db.execute(
        """
        INSERT INTO foods (canteen_id, created_by, food_name, price, stock, category, image_path)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (int(canteen_id), int(created_by), food_name.strip(), int(price), int(stock), category, image_path),
    )
    new_food_id = cur.lastrowid
    log_activity(
        action="FOOD_CREATED",
        category="menu",
        description=f"Menambahkan menu {food_name.strip()} ({format_rupiah(price)} · {int(stock)} porsi · {category}).",
        target_type="food",
        target_id=new_food_id,
        commit=False,
    )
    db.commit()
    return get_food_by_id(new_food_id)


def update_food(food_id, canteen_id, food_name=None, price=None, stock=None, category=None, image_path=None, remove_image=False):
    """
    Memperbarui informasi dan/atau stok makanan milik Mitra Kantin (PRD FR-36).
    Memastikan kepemilikan kantin agar mitra lain tidak bisa mengubah menu ini.
    """
    db = get_db()
    existing = db.execute(
        "SELECT * FROM foods WHERE food_id = ? AND canteen_id = ?",
        (int(food_id), int(canteen_id)),
    ).fetchone()
    if not existing:
        return None, "Makanan tidak ditemukan atau bukan milik kantin Anda."

    new_name = food_name.strip() if food_name is not None else existing["food_name"]
    new_price = int(price) if price is not None else existing["price"]
    new_stock = int(stock) if stock is not None else existing["stock"]
    new_cat = category if category is not None else existing["category"]

    if not new_name:
        return None, "Nama makanan wajib diisi."
    if new_price <= 0:
        return None, "Harga harus berupa bilangan bulat positif."
    if new_stock < 0:
        return None, "Jumlah porsi tidak boleh negatif."
    if new_cat not in ("Makanan", "Minuman", "Camilan"):
        return None, "Kategori makanan tidak valid."

    new_image = existing["image_path"]
    if remove_image:
        delete_uploaded_image(existing["image_path"])
        new_image = None
    elif image_path is not None:
        delete_uploaded_image(existing["image_path"])
        new_image = image_path

    db.execute(
        """
        UPDATE foods
        SET food_name = ?, price = ?, stock = ?, category = ?, image_path = ?, updated_at = CURRENT_TIMESTAMP
        WHERE food_id = ? AND canteen_id = ?
        """,
        (new_name, new_price, new_stock, new_cat, new_image, int(food_id), int(canteen_id)),
    )
    log_activity(
        action="FOOD_UPDATED",
        category="menu",
        description=f"Memperbarui menu {new_name} (harga {format_rupiah(new_price)} · stok {new_stock} porsi).",
        target_type="food",
        target_id=food_id,
        commit=False,
    )
    db.commit()
    return get_food_by_id(food_id), None


def delete_food(food_id, canteen_id):
    """Menghapus makanan milik Mitra Kantin (riwayat pesanan lama tetap aman via food_name_snapshot)."""
    db = get_db()
    existing = db.execute(
        "SELECT * FROM foods WHERE food_id = ? AND canteen_id = ?",
        (int(food_id), int(canteen_id)),
    ).fetchone()
    if not existing:
        return False, "Makanan tidak ditemukan atau bukan milik kantin Anda."

    delete_uploaded_image(existing["image_path"])
    db.execute(
        "DELETE FROM foods WHERE food_id = ? AND canteen_id = ?",
        (int(food_id), int(canteen_id)),
    )
    log_activity(
        action="FOOD_DELETED",
        category="menu",
        description=f"Menghapus menu {existing['food_name']} dari katalog kantin.",
        target_type="food",
        target_id=food_id,
        commit=False,
    )
    db.commit()
    return True, None
