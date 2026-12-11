"""
Layanan Keranjang, Checkout Transaksional, dan Pengelolaan Status Pesanan
(PRD FR-17 s/d FR-25, FR-37 s/d FR-39, Bagian 6.3 s/d 6.7, Bagian 7, Bagian 11.7 & 11.8).
"""

import sqlite3
from flask import current_app
from pringku.db import get_db
from pringku.helpers import ORDER_STATUS_META, format_rupiah, get_stock_status
from pringku.services.activity_log_service import log_activity
from pringku.services.notification_service import create_notification, notify_canteen_mitras


# ============================================================================
# KERANJANG MAHASISWA (tersimpan di SQLite agar konsisten antar sesi)
# ============================================================================

def get_cart_summary(user_id):
    """Mengambil seluruh item keranjang Mahasiswa beserta subtotal dan total porsi."""
    db = get_db()
    rows = db.execute(
        """
        SELECT
            c.cart_item_id,
            c.food_id,
            c.quantity,
            f.food_name,
            f.price,
            f.stock,
            f.image_path,
            k.canteen_id,
            k.canteen_name,
            k.location_label
        FROM cart_items c
        JOIN foods f ON f.food_id = c.food_id
        JOIN kantins k ON k.canteen_id = f.canteen_id
        WHERE c.user_id = ?
        ORDER BY c.cart_item_id ASC
        """,
        (user_id,),
    ).fetchall()

    items = []
    total_portions = 0
    total_price = 0
    for r in rows:
        item = dict(r)
        item["subtotal"] = item["price"] * item["quantity"]
        item["price_formatted"] = format_rupiah(item["price"])
        item["subtotal_formatted"] = format_rupiah(item["subtotal"])
        item["stock_status"] = get_stock_status(item["stock"])
        item["stock_insufficient"] = item["quantity"] > item["stock"] or item["stock"] <= 0
        total_portions += item["quantity"]
        total_price += item["subtotal"]
        items.append(item)

    return {
        "items": items,
        "total_portions": total_portions,
        "total_price": total_price,
        "total_price_formatted": format_rupiah(total_price),
    }


def get_cart_count(user_id):
    """Mengembalikan jumlah total porsi di keranjang untuk badge navigasi (FR-18)."""
    db = get_db()
    row = db.execute(
        "SELECT COALESCE(SUM(quantity), 0) AS total FROM cart_items WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    return int(row["total"]) if row else 0


def add_to_cart(user_id, food_id, quantity=1):
    """
    Menambahkan makanan ke keranjang dengan validasi stok (PRD FR-18, §6.2, §6.3).
    """
    try:
        qty = int(quantity)
    except (TypeError, ValueError):
        return None, "Jumlah pesanan tidak valid.", 400

    if qty < 1:
        return None, "Jumlah pesanan minimal 1 porsi.", 400

    db = get_db()
    food = db.execute("SELECT * FROM foods WHERE food_id = ?", (int(food_id),)).fetchone()
    if not food:
        return None, "Makanan tidak ditemukan.", 404
    if food["stock"] <= 0:
        return None, "Maaf, stok makanan ini sudah habis.", 400

    existing = db.execute(
        "SELECT * FROM cart_items WHERE user_id = ? AND food_id = ?",
        (user_id, int(food_id)),
    ).fetchone()
    new_qty = (existing["quantity"] if existing else 0) + qty

    if new_qty > food["stock"]:
        return (
            None,
            f"Stok {food['food_name']} hanya tersisa {food['stock']} porsi.",
            400,
        )

    if existing:
        db.execute(
            "UPDATE cart_items SET quantity = ?, updated_at = CURRENT_TIMESTAMP WHERE cart_item_id = ?",
            (new_qty, existing["cart_item_id"]),
        )
    else:
        db.execute(
            "INSERT INTO cart_items (user_id, food_id, quantity) VALUES (?, ?, ?)",
            (user_id, int(food_id), new_qty),
        )
    db.commit()
    return get_cart_summary(user_id), None, 200


def update_cart_item(user_id, food_id, quantity):
    """Mengubah jumlah item keranjang; jika <= 0 maka item dihapus."""
    try:
        qty = int(quantity)
    except (TypeError, ValueError):
        return None, "Jumlah pesanan tidak valid.", 400

    db = get_db()
    if qty <= 0:
        db.execute(
            "DELETE FROM cart_items WHERE user_id = ? AND food_id = ?",
            (user_id, int(food_id)),
        )
        db.commit()
        return get_cart_summary(user_id), None, 200

    food = db.execute("SELECT * FROM foods WHERE food_id = ?", (int(food_id),)).fetchone()
    if not food:
        return None, "Makanan tidak ditemukan.", 404
    if qty > food["stock"]:
        return (
            None,
            f"Jumlah melebihi stok tersedia ({food['stock']} porsi).",
            400,
        )

    db.execute(
        """
        UPDATE cart_items
        SET quantity = ?, updated_at = CURRENT_TIMESTAMP
        WHERE user_id = ? AND food_id = ?
        """,
        (qty, user_id, int(food_id)),
    )
    db.commit()
    return get_cart_summary(user_id), None, 200


def remove_cart_item(user_id, food_id):
    """Menghapus satu item makanan dari keranjang."""
    db = get_db()
    db.execute(
        "DELETE FROM cart_items WHERE user_id = ? AND food_id = ?",
        (user_id, int(food_id)),
    )
    db.commit()
    return get_cart_summary(user_id)


def clear_cart(user_id):
    """Mengosongkan seluruh isi keranjang Mahasiswa."""
    db = get_db()
    db.execute("DELETE FROM cart_items WHERE user_id = ?", (user_id,))
    db.commit()
    return get_cart_summary(user_id)


# ============================================================================
# CHECKOUT ATOMIK & PEMBUATAN PESANAN (PRD FR-19, FR-20, §6.3, §6.4, §11.7)
# ============================================================================

def _generate_next_order_id(db):
    """Menghasilkan nomor pesanan berurutan yang mudah dibaca, mis. TRX-0001."""
    rows = db.execute("SELECT order_id FROM orders").fetchall()
    max_num = 0
    for r in rows:
        oid = r["order_id"] or ""
        if oid.startswith("TRX-"):
            try:
                num = int(oid.split("-", 1)[1])
                if num > max_num:
                    max_num = num
            except ValueError:
                pass
    return f"TRX-{max_num + 1:04d}"


def _validate_checkout_inputs(pickup_slot, payment_method):
    valid_slots = current_app.config["PICKUP_SLOTS"]
    valid_methods = current_app.config["PAYMENT_METHODS"]
    if pickup_slot not in valid_slots:
        return "Silakan pilih waktu pengambilan yang valid."
    if payment_method not in valid_methods:
        return "Silakan pilih metode pembayaran (QRIS atau Tunai)."
    return None


def checkout_items(user_id, buyer_name, items_to_order, pickup_slot, payment_method, clear_user_cart=True):
    """
    Memproses checkout dalam SATU transaksi SQLite atomik (`BEGIN IMMEDIATE`).
    - Memvalidasi stok seluruh item sebelum mengubah data apa pun.
    - Mencegah stok negatif dan race condition antar checkout bersamaan.
    - Membuat SATU pesanan tersendiri per item makanan (sesuai PRD FR-19 & §11.7).
    - Menyimpan snapshot harga satuan (`unit_price`) & nama makanan (`food_name_snapshot`).
    - Mengirim notifikasi nyata kepada Mitra Kantin terkait.
    """
    err = _validate_checkout_inputs(pickup_slot, payment_method)
    if err:
        return None, err, 400

    if not items_to_order:
        return None, "Keranjang masih kosong. Tambahkan makanan terlebih dahulu.", 400

    db = get_db()
    created_orders = []

    try:
        # Kunci tulis langsung agar dua checkout bersamaan tidak saling menyerobot stok (§6.4.5)
        db.execute("BEGIN IMMEDIATE")

        # 1. Validasi seluruh item terlebih dahulu sebelum mutasi stok
        validated_rows = []
        for req_item in items_to_order:
            food_id = int(req_item["food_id"])
            qty = int(req_item["quantity"])
            if qty < 1:
                raise ValueError("Jumlah pesanan minimal 1 porsi.")

            food = db.execute(
                """
                SELECT f.*, k.location_label
                FROM foods f
                JOIN kantins k ON k.canteen_id = f.canteen_id
                WHERE f.food_id = ?
                """,
                (food_id,),
            ).fetchone()
            if not food:
                raise LookupError("Salah satu makanan di keranjang sudah tidak tersedia.")
            if food["stock"] < qty:
                raise RuntimeError(
                    f"Stok {food['food_name']} tidak mencukupi (tersisa {food['stock']} porsi). "
                    "Silakan periksa kembali keranjang Anda."
                )
            validated_rows.append((food, qty))

        # 2. Kurangi stok & buat satu pesanan per item makanan
        is_paid = 1 if payment_method == "QRIS" else 0
        for food, qty in validated_rows:
            cur = db.execute(
                """
                UPDATE foods
                SET stock = stock - ?, updated_at = CURRENT_TIMESTAMP
                WHERE food_id = ? AND stock >= ?
                """,
                (qty, food["food_id"], qty),
            )
            if cur.rowcount != 1:
                raise RuntimeError(
                    f"Stok {food['food_name']} baru saja berubah dan tidak lagi mencukupi."
                )

            order_id = _generate_next_order_id(db)
            unit_price = int(food["price"])
            total_price = unit_price * qty

            db.execute(
                """
                INSERT INTO orders (
                    order_id, user_id, food_id, food_name_snapshot, canteen_id,
                    quantity, unit_price, total_price, pickup_slot,
                    payment_method, paid, status
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Waiting')
                """,
                (
                    order_id,
                    user_id,
                    food["food_id"],
                    food["food_name"],
                    food["canteen_id"],
                    qty,
                    unit_price,
                    total_price,
                    pickup_slot,
                    payment_method,
                    is_paid,
                ),
            )

            # Notifikasi ke Mitra Kantin pemilik makanan
            notify_canteen_mitras(
                canteen_id=food["canteen_id"],
                title="Pesanan Baru Diterima",
                message=f"{buyer_name} memesan {food['food_name']} ({qty}x) · Ambil {pickup_slot} WIB.",
                notification_type="order_new",
                order_id=order_id,
                commit=False,
            )

            log_activity(
                action="ORDER_CREATED",
                category="order",
                description=f"Membuat pesanan #{order_id} ({food['food_name']} {qty}x · {format_rupiah(total_price)} · {payment_method}).",
                target_type="order",
                target_id=order_id,
                commit=False,
            )

            created_orders.append(
                {
                    "order_id": order_id,
                    "food_name": food["food_name"],
                    "quantity": qty,
                    "total_price": total_price,
                    "total_price_formatted": format_rupiah(total_price),
                    "payment_method": payment_method,
                    "paid": bool(is_paid),
                    "status": "Waiting",
                }
            )

        # 3. Kosongkan keranjang jika checkout berasal dari keranjang
        if clear_user_cart:
            db.execute("DELETE FROM cart_items WHERE user_id = ?", (user_id,))

        db.commit()
        return created_orders, None, 201

    except ValueError as exc:
        db.rollback()
        return None, str(exc), 400
    except LookupError as exc:
        db.rollback()
        return None, str(exc), 404
    except RuntimeError as exc:
        db.rollback()
        return None, str(exc), 409
    except sqlite3.Error:
        db.rollback()
        return None, "Terjadi kesalahan saat memproses pesanan. Silakan coba lagi.", 500


def checkout_from_cart(user_id, buyer_name, pickup_slot, payment_method):
    """Melakukan checkout untuk seluruh isi keranjang Mahasiswa."""
    cart = get_cart_summary(user_id)
    if not cart["items"]:
        return None, "Keranjang masih kosong.", 400
    items_payload = [
        {"food_id": item["food_id"], "quantity": item["quantity"]}
        for item in cart["items"]
    ]
    return checkout_items(
        user_id=user_id,
        buyer_name=buyer_name,
        items_to_order=items_payload,
        pickup_slot=pickup_slot,
        payment_method=payment_method,
        clear_user_cart=True,
    )


# ============================================================================
# DAFTAR PESANAN & TRANSISI STATUS (PRD FR-22 s/d FR-25, FR-37 s/d FR-39)
# ============================================================================

def _enrich_order(row):
    item = dict(row)
    meta = ORDER_STATUS_META.get(item["status"], ORDER_STATUS_META["Waiting"])
    item["status_meta"] = meta
    item["paid"] = bool(item["paid"])
    item["total_price_formatted"] = format_rupiah(item["total_price"])
    item["unit_price_formatted"] = format_rupiah(item["unit_price"])
    item["can_student_cancel"] = item["status"] in ("Waiting", "Confirmed")
    item["can_student_confirm_pickup"] = item["status"] == "Ready"
    item["unpaid_completed_warning"] = (
        item["status"] == "Completed"
        and item["payment_method"] == "Tunai"
        and not item["paid"]
    )

    # Ringkasan badge Mahasiswa pada kartu Pesanan Saya (FR-22)
    if item["status"] in ("Waiting", "Confirmed", "Preparing", "Ready"):
        item["student_group"] = "pickup"
        item["student_group_label"] = "Untuk Diambil" if item["status"] == "Waiting" else meta["label"]
    elif item["status"] == "Completed":
        item["student_group"] = "completed"
        item["student_group_label"] = "Selesai"
    else:
        item["student_group"] = "cancelled"
        item["student_group_label"] = "Dibatalkan"

    # Label pembayaran
    if item["payment_method"] == "QRIS":
        item["payment_label"] = "QRIS · Sudah Dibayar" if item["paid"] else "QRIS · Belum Dibayar"
    else:
        item["payment_label"] = "Tunai · Sudah Dibayar" if item["paid"] else "Tunai · Belum Dibayar"

    return item


def get_order_by_id(order_id):
    db = get_db()
    row = db.execute(
        """
        SELECT
            o.*,
            u.name AS buyer_name,
            u.phone_number AS buyer_phone,
            k.canteen_name,
            k.location_label,
            f.image_path AS food_image
        FROM orders o
        JOIN users u ON u.user_id = o.user_id
        JOIN kantins k ON k.canteen_id = o.canteen_id
        LEFT JOIN foods f ON f.food_id = o.food_id
        WHERE o.order_id = ?
        """,
        (order_id,),
    ).fetchone()
    return _enrich_order(row) if row else None


def list_student_orders(user_id, filter_tab="all"):
    """Mengambil daftar pesanan milik Mahasiswa tertentu (PRD FR-22)."""
    db = get_db()
    conditions = ["o.user_id = ?"]
    params = [user_id]

    if filter_tab == "pickup":
        conditions.append("o.status IN ('Waiting', 'Confirmed', 'Preparing', 'Ready')")
    elif filter_tab == "completed":
        conditions.append("o.status = 'Completed'")
    elif filter_tab == "cancelled":
        conditions.append("o.status = 'Cancelled'")

    rows = db.execute(
        f"""
        SELECT
            o.*,
            u.name AS buyer_name,
            u.phone_number AS buyer_phone,
            k.canteen_name,
            k.location_label,
            f.image_path AS food_image
        FROM orders o
        JOIN users u ON u.user_id = o.user_id
        JOIN kantins k ON k.canteen_id = o.canteen_id
        LEFT JOIN foods f ON f.food_id = o.food_id
        WHERE {' AND '.join(conditions)}
        ORDER BY o.created_at DESC, o.order_id DESC
        """,
        params,
    ).fetchall()
    return [_enrich_order(r) for r in rows]


def list_mitra_orders(canteen_id, status_filter="all", limit=None):
    """Mengambil pesanan masuk khusus untuk kantin milik Mitra (PRD FR-37, FR-38, §6.1.4)."""
    db = get_db()
    conditions = ["o.canteen_id = ?"]
    params = [int(canteen_id)]

    valid_statuses = {"Waiting", "Confirmed", "Preparing", "Ready", "Completed", "Cancelled"}
    if status_filter in valid_statuses:
        conditions.append("o.status = ?")
        params.append(status_filter)

    limit_sql = f"LIMIT {int(limit)}" if limit else ""
    rows = db.execute(
        f"""
        SELECT
            o.*,
            u.name AS buyer_name,
            u.phone_number AS buyer_phone,
            k.canteen_name,
            k.location_label,
            f.image_path AS food_image
        FROM orders o
        JOIN users u ON u.user_id = o.user_id
        JOIN kantins k ON k.canteen_id = o.canteen_id
        LEFT JOIN foods f ON f.food_id = o.food_id
        WHERE {' AND '.join(conditions)}
        ORDER BY o.created_at DESC, o.order_id DESC
        {limit_sql}
        """,
        params,
    ).fetchall()
    return [_enrich_order(r) for r in rows]


def cancel_student_order(order_id, user_id):
    """
    Pembatalan pesanan oleh Mahasiswa (PRD FR-24, §6.4.2, §6.5.4).
    Hanya diizinkan saat status Waiting atau Confirmed.
    Mengubah status menjadi Cancelled dan mengembalikan stok dalam SATU transaksi.
    """
    db = get_db()
    try:
        db.execute("BEGIN IMMEDIATE")
        order = db.execute(
            """
            SELECT o.*, u.name AS buyer_name, k.location_label
            FROM orders o
            JOIN users u ON u.user_id = o.user_id
            JOIN kantins k ON k.canteen_id = o.canteen_id
            WHERE o.order_id = ? AND o.user_id = ?
            """,
            (order_id, user_id),
        ).fetchone()
        if not order:
            db.rollback()
            return None, "Pesanan tidak ditemukan.", 404

        if order["status"] not in ("Waiting", "Confirmed"):
            db.rollback()
            return (
                None,
                "Pesanan tidak dapat dibatalkan karena sudah dalam tahap disiapkan, siap, selesai, atau dibatalkan.",
                400,
            )

        db.execute(
            """
            UPDATE orders
            SET status = 'Cancelled', updated_at = CURRENT_TIMESTAMP
            WHERE order_id = ?
            """,
            (order_id,),
        )

        # Kembalikan stok makanan jika record makanan masih ada
        if order["food_id"] is not None:
            db.execute(
                """
                UPDATE foods
                SET stock = stock + ?, updated_at = CURRENT_TIMESTAMP
                WHERE food_id = ?
                """,
                (order["quantity"], order["food_id"]),
            )

        notify_canteen_mitras(
            canteen_id=order["canteen_id"],
            title="Pesanan Dibatalkan",
            message=f"{order['buyer_name']} membatalkan pesanan #{order_id} ({order['food_name_snapshot']} {order['quantity']}x). Stok telah dikembalikan.",
            notification_type="order_cancelled",
            order_id=order_id,
            commit=False,
        )

        log_activity(
            action="ORDER_CANCELLED",
            category="order",
            description=f"Membatalkan pesanan #{order_id} ({order['food_name_snapshot']} {order['quantity']}x). Stok dikembalikan.",
            target_type="order",
            target_id=order_id,
            commit=False,
        )

        db.commit()
        return get_order_by_id(order_id), None, 200
    except sqlite3.Error:
        db.rollback()
        return None, "Gagal membatalkan pesanan.", 500


def confirm_student_pickup(order_id, user_id):
    """
    Konfirmasi pengambilan oleh Mahasiswa saat status Ready -> Completed (PRD FR-25).
    """
    db = get_db()
    order = db.execute(
        """
        SELECT o.*, u.name AS buyer_name, k.location_label
        FROM orders o
        JOIN users u ON u.user_id = o.user_id
        JOIN kantins k ON k.canteen_id = o.canteen_id
        WHERE o.order_id = ? AND o.user_id = ?
        """,
        (order_id, user_id),
    ).fetchone()
    if not order:
        return None, "Pesanan tidak ditemukan.", 404
    if order["status"] != "Ready":
        return None, "Konfirmasi pengambilan hanya tersedia saat pesanan berstatus Siap Diambil.", 400

    db.execute(
        "UPDATE orders SET status = 'Completed', updated_at = CURRENT_TIMESTAMP WHERE order_id = ?",
        (order_id,),
    )
    notify_canteen_mitras(
        canteen_id=order["canteen_id"],
        title="Pesanan Telah Diambil",
        message=f"{order['buyer_name']} mengonfirmasi pesanan #{order_id} ({order['food_name_snapshot']}) sudah diambil.",
        notification_type="order_completed",
        order_id=order_id,
        commit=False,
    )
    log_activity(
        action="ORDER_PICKUP_CONFIRMED",
        category="order",
        description=f"Mengonfirmasi pengambilan pesanan #{order_id} ({order['food_name_snapshot']}).",
        target_type="order",
        target_id=order_id,
        commit=False,
    )
    db.commit()
    return get_order_by_id(order_id), None, 200


# Peta transisi sah untuk Mitra (PRD FR-39, §6.5, §7.2)
MITRA_FORWARD_TRANSITIONS = {
    "Waiting": "Confirmed",
    "Confirmed": "Preparing",
    "Preparing": "Ready",
    "Ready": "Completed",
}

MITRA_BACKWARD_TRANSITIONS = {
    "Confirmed": "Waiting",
    "Preparing": "Confirmed",
    "Ready": "Preparing",
}


def update_mitra_order_status(order_id, canteen_id, direction="next"):
    """
    Memperbarui status pesanan oleh Mitra Kantin (PRD FR-39).
    - direction='next': maju satu tahap sesuai alur normal Waiting -> Confirmed -> Preparing -> Ready -> Completed.
    - direction='prev': mundur satu tahap (hanya untuk Confirmed, Preparing, Ready sebagai koreksi salah pencet).
    - Status Completed dan Cancelled TIDAK BOLEH diubah kembali (§6.5.7, §6.5.8).
    """
    db = get_db()
    order = db.execute(
        """
        SELECT o.*, k.location_label
        FROM orders o
        JOIN kantins k ON k.canteen_id = o.canteen_id
        WHERE o.order_id = ? AND o.canteen_id = ?
        """,
        (order_id, int(canteen_id)),
    ).fetchone()
    if not order:
        return None, "Pesanan tidak ditemukan atau bukan milik kantin Anda.", 404

    current_status = order["status"]
    if current_status in ("Completed", "Cancelled"):
        return None, f"Pesanan berstatus {current_status} tidak dapat diubah lagi.", 400

    if direction == "prev":
        new_status = MITRA_BACKWARD_TRANSITIONS.get(current_status)
        if not new_status:
            return None, "Pesanan tidak dapat dikembalikan ke tahap sebelumnya.", 400
    else:
        new_status = MITRA_FORWARD_TRANSITIONS.get(current_status)
        if not new_status:
            return None, "Tidak ada tahap selanjutnya untuk status pesanan ini.", 400

    db.execute(
        "UPDATE orders SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE order_id = ?",
        (new_status, order_id),
    )

    # Buat notifikasi untuk Mahasiswa pada tonggak penting (FR-26)
    if new_status == "Confirmed":
        create_notification(
            user_id=order["user_id"],
            title="Pesanan Dikonfirmasi",
            message=f"Pesanan #{order_id} ({order['food_name_snapshot']}) di {order['location_label']} telah dikonfirmasi oleh mitra.",
            notification_type="order_confirmed",
            order_id=order_id,
        )
    elif new_status == "Ready":
        create_notification(
            user_id=order["user_id"],
            title="Pesanan Siap Diambil",
            message=f"Makanan #{order_id} ({order['food_name_snapshot']}) di {order['location_label']} sudah siap. Silakan ambil sekarang!",
            notification_type="order_ready",
            order_id=order_id,
        )
    elif new_status == "Completed":
        create_notification(
            user_id=order["user_id"],
            title="Pesanan Selesai",
            message=f"Terima kasih! Pesanan #{order_id} ({order['food_name_snapshot']}) telah selesai. Kamu ikut menyelamatkan makanan!",
            notification_type="order_completed",
            order_id=order_id,
        )

    new_status_label = ORDER_STATUS_META.get(new_status, {}).get("label", new_status)
    log_activity(
        action="ORDER_STATUS_UPDATED",
        category="order",
        description=f"Memperbarui status pesanan #{order_id} ({order['food_name_snapshot']}) dari {current_status} ke {new_status_label}.",
        target_type="order",
        target_id=order_id,
        commit=False,
    )

    db.commit()
    return get_order_by_id(order_id), None, 200


def mark_cash_order_paid(order_id, canteen_id):
    """
    Konfirmasi penerimaan pembayaran Tunai oleh Mitra Kantin (PRD FR-20, §6.6.10-12).
    """
    db = get_db()
    order = db.execute(
        "SELECT * FROM orders WHERE order_id = ? AND canteen_id = ?",
        (order_id, int(canteen_id)),
    ).fetchone()
    if not order:
        return None, "Pesanan tidak ditemukan atau bukan milik kantin Anda.", 404
    if order["status"] == "Cancelled":
        return None, "Pesanan yang dibatalkan tidak memiliki pembayaran.", 400
    if order["payment_method"] != "Tunai":
        return None, "Tombol ini hanya untuk konfirmasi pembayaran Tunai.", 400
    if order["paid"]:
        return get_order_by_id(order_id), None, 200

    db.execute(
        "UPDATE orders SET paid = 1, updated_at = CURRENT_TIMESTAMP WHERE order_id = ?",
        (order_id,),
    )
    log_activity(
        action="ORDER_MARKED_PAID",
        category="order",
        description=f"Mengonfirmasi pembayaran tunai untuk pesanan #{order_id} ({order['food_name_snapshot']}).",
        target_type="order",
        target_id=order_id,
        commit=False,
    )
    db.commit()
    return get_order_by_id(order_id), None, 200
