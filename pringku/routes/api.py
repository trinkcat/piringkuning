"""
JSON API Endpoints untuk interaksi dinamis antarmuka (modal, keranjang, checkout,
pembaruan status pesanan, manajemen menu/stok mitra, dan grafik laporan).

Semua endpoint memvalidasi autentikasi, peran, dan kepemilikan data di backend.
"""

from flask import Blueprint, g, jsonify, request
from pringku.auth_utils import login_required, role_required
from pringku.helpers import delete_uploaded_image, save_uploaded_image
from pringku.services.activity_log_service import list_activity_logs
from pringku.services.admin_service import (
    create_user,
    delete_user,
    get_user_by_id,
    list_users,
    set_user_active_status,
    update_user,
)
from pringku.services.food_service import (
    delete_food,
    get_food_by_id,
    list_foods,
    update_food,
)
from pringku.services.order_service import (
    add_to_cart,
    cancel_student_order,
    checkout_from_cart,
    checkout_items,
    clear_cart,
    confirm_student_pickup,
    get_cart_count,
    get_cart_summary,
    get_order_by_id,
    mark_cash_order_paid,
    remove_cart_item,
    update_cart_item,
    update_mitra_order_status,
)
from pringku.services.report_service import get_global_impact_summary, get_mitra_sales_report

api_bp = Blueprint("api", __name__, url_prefix="/api")


# ============================================================================
# KATALOG MAKANAN (Mahasiswa)
# ============================================================================

@api_bp.route("/foods", methods=["GET"])
@role_required("Mahasiswa")
def api_list_foods():
    foods = list_foods(
        query=request.args.get("q", ""),
        category=request.args.get("category", ""),
        canteen_id=request.args.get("canteen_id", ""),
        price_range=request.args.get("price_range", ""),
        availability=request.args.get("availability", ""),
        sort_by=request.args.get("sort_by", "recommended"),
        limit=request.args.get("limit", type=int),
    )
    return jsonify({"foods": foods, "count": len(foods)})


@api_bp.route("/foods/<int:food_id>", methods=["GET"])
@login_required
def api_food_detail(food_id):
    food = get_food_by_id(food_id)
    if not food:
        return jsonify({"error": "Makanan tidak ditemukan."}), 404
    # Mitra hanya boleh melihat detail makanan miliknya sendiri di API manajemen
    if g.user["role"] == "Mitra Kantin" and food["canteen_id"] != g.user["canteen_id"]:
        return jsonify({"error": "Anda tidak memiliki akses ke makanan kantin lain."}), 403
    return jsonify({"food": food})


# ============================================================================
# KERANJANG & CHECKOUT (Mahasiswa)
# ============================================================================

@api_bp.route("/cart", methods=["GET"])
@role_required("Mahasiswa")
def api_get_cart():
    return jsonify(get_cart_summary(g.user["user_id"]))


@api_bp.route("/cart/add", methods=["POST"])
@role_required("Mahasiswa")
def api_add_to_cart():
    data = request.get_json(silent=True) or {}
    food_id = data.get("food_id")
    quantity = data.get("quantity", 1)
    if not food_id:
        return jsonify({"error": "ID makanan wajib disertakan."}), 400

    cart, err, status = add_to_cart(g.user["user_id"], food_id, quantity)
    if err:
        return jsonify({"error": err}), status
    return jsonify({"message": "Makanan ditambahkan ke keranjang.", "cart": cart}), 200


@api_bp.route("/cart/update", methods=["POST"])
@role_required("Mahasiswa")
def api_update_cart():
    data = request.get_json(silent=True) or {}
    food_id = data.get("food_id")
    quantity = data.get("quantity")
    if food_id is None or quantity is None:
        return jsonify({"error": "Parameter food_id dan quantity wajib diisi."}), 400

    cart, err, status = update_cart_item(g.user["user_id"], food_id, quantity)
    if err:
        return jsonify({"error": err}), status
    return jsonify({"cart": cart}), 200


@api_bp.route("/cart/remove", methods=["POST"])
@role_required("Mahasiswa")
def api_remove_cart():
    data = request.get_json(silent=True) or {}
    food_id = data.get("food_id")
    if not food_id:
        return jsonify({"error": "Parameter food_id wajib diisi."}), 400
    cart = remove_cart_item(g.user["user_id"], food_id)
    return jsonify({"message": "Item dihapus dari keranjang.", "cart": cart}), 200


@api_bp.route("/cart/clear", methods=["POST"])
@role_required("Mahasiswa")
def api_clear_cart():
    cart = clear_cart(g.user["user_id"])
    return jsonify({"message": "Keranjang dikosongkan.", "cart": cart}), 200


@api_bp.route("/checkout", methods=["POST"])
@role_required("Mahasiswa")
def api_checkout():
    """
    Mendukung dua mode:
    - mode='cart' (default): checkout seluruh item keranjang & mengosongkan keranjang.
    - mode='direct': tombol 'Pesan Sekarang' dari Modal Detail Makanan (1 item langsung).
    """
    data = request.get_json(silent=True) or {}
    pickup_slot = (data.get("pickup_slot") or "").strip()
    payment_method = (data.get("payment_method") or "").strip()
    mode = data.get("mode", "cart")

    if mode == "direct":
        food_id = data.get("food_id")
        quantity = data.get("quantity", 1)
        if not food_id:
            return jsonify({"error": "Makanan yang dipesan tidak valid."}), 400
        orders, err, status = checkout_items(
            user_id=g.user["user_id"],
            buyer_name=g.user["name"],
            items_to_order=[{"food_id": food_id, "quantity": quantity}],
            pickup_slot=pickup_slot,
            payment_method=payment_method,
            clear_user_cart=False,
        )
    else:
        orders, err, status = checkout_from_cart(
            user_id=g.user["user_id"],
            buyer_name=g.user["name"],
            pickup_slot=pickup_slot,
            payment_method=payment_method,
        )

    if err:
        return jsonify({"error": err}), status

    return jsonify(
        {
            "message": f"Pesanan berhasil dibuat ({len(orders)} pesanan).",
            "orders": orders,
            "cart_count": get_cart_count(g.user["user_id"]),
        }
    ), 201


# ============================================================================
# PESANAN MAHASISWA
# ============================================================================

@api_bp.route("/orders/<order_id>", methods=["GET"])
@login_required
def api_order_detail(order_id):
    order = get_order_by_id(order_id)
    if not order:
        return jsonify({"error": "Pesanan tidak ditemukan."}), 404

    if g.user["role"] == "Mahasiswa" and order["user_id"] != g.user["user_id"]:
        return jsonify({"error": "Anda tidak memiliki akses ke pesanan ini."}), 403
    if g.user["role"] == "Mitra Kantin" and order["canteen_id"] != g.user["canteen_id"]:
        return jsonify({"error": "Pesanan ini bukan milik kantin Anda."}), 403

    return jsonify({"order": order})


@api_bp.route("/orders/<order_id>/cancel", methods=["POST"])
@role_required("Mahasiswa")
def api_student_cancel_order(order_id):
    order, err, status = cancel_student_order(order_id, g.user["user_id"])
    if err:
        return jsonify({"error": err}), status
    return jsonify({"message": "Pesanan dibatalkan dan stok telah dikembalikan.", "order": order})


@api_bp.route("/orders/<order_id>/confirm-pickup", methods=["POST"])
@role_required("Mahasiswa")
def api_student_confirm_pickup(order_id):
    order, err, status = confirm_student_pickup(order_id, g.user["user_id"])
    if err:
        return jsonify({"error": err}), status
    return jsonify(
        {
            "message": "Terima kasih! Pesanan ditandai sudah diambil.",
            "order": order,
            "impact": get_global_impact_summary(),
        }
    )


# ============================================================================
# PESANAN, MENU, & LAPORAN MITRA KANTIN
# ============================================================================

@api_bp.route("/mitra/orders/<order_id>/status", methods=["POST"])
@role_required("Mitra Kantin")
def api_mitra_update_order_status(order_id):
    data = request.get_json(silent=True) or {}
    direction = data.get("direction", "next")
    if direction not in ("next", "prev"):
        return jsonify({"error": "Arah perubahan status tidak valid."}), 400

    order, err, status = update_mitra_order_status(
        order_id=order_id,
        canteen_id=g.user["canteen_id"],
        direction=direction,
    )
    if err:
        return jsonify({"error": err}), status

    return jsonify(
        {
            "message": f"Status pesanan #{order_id} diperbarui menjadi {order['status_meta']['label']}.",
            "order": order,
            "impact": get_global_impact_summary(),
        }
    )


@api_bp.route("/mitra/orders/<order_id>/mark-paid", methods=["POST"])
@role_required("Mitra Kantin")
def api_mitra_mark_paid(order_id):
    order, err, status = mark_cash_order_paid(order_id, g.user["canteen_id"])
    if err:
        return jsonify({"error": err}), status
    return jsonify({"message": "Pembayaran tunai berhasil dikonfirmasi.", "order": order})


@api_bp.route("/mitra/foods/<int:food_id>/stock", methods=["POST"])
@role_required("Mitra Kantin")
def api_mitra_update_stock(food_id):
    data = request.get_json(silent=True) or {}
    existing = get_food_by_id(food_id)
    if not existing or existing["canteen_id"] != g.user["canteen_id"]:
        return jsonify({"error": "Makanan tidak ditemukan atau bukan milik kantin Anda."}), 404

    if "delta" in data:
        try:
            new_stock = existing["stock"] + int(data["delta"])
        except (TypeError, ValueError):
            return jsonify({"error": "Nilai perubahan stok tidak valid."}), 400
    elif "stock" in data:
        try:
            new_stock = int(data["stock"])
        except (TypeError, ValueError):
            return jsonify({"error": "Nilai stok tidak valid."}), 400
    else:
        return jsonify({"error": "Sertakan parameter stock atau delta."}), 400

    if new_stock < 0:
        return jsonify({"error": "Stok tidak boleh kurang dari 0."}), 400

    updated, err = update_food(food_id=food_id, canteen_id=g.user["canteen_id"], stock=new_stock)
    if err:
        return jsonify({"error": err}), 400
    return jsonify({"message": f"Stok {updated['food_name']} diperbarui menjadi {updated['stock']} porsi.", "food": updated})


@api_bp.route("/mitra/foods/<int:food_id>/edit", methods=["POST"])
@role_required("Mitra Kantin")
def api_mitra_edit_food(food_id):
    # Mendukung multipart/form-data (dengan unggah foto) maupun JSON
    if request.content_type and "multipart/form-data" in request.content_type:
        food_name = (request.form.get("food_name") or "").strip()
        price_raw = request.form.get("price")
        stock_raw = request.form.get("stock")
        category = (request.form.get("category") or "").strip()
        remove_image = request.form.get("remove_image") == "1"
        photo_file = request.files.get("food_image")
    else:
        data = request.get_json(silent=True) or {}
        food_name = (data.get("food_name") or "").strip()
        price_raw = data.get("price")
        stock_raw = data.get("stock")
        category = (data.get("category") or "").strip()
        remove_image = bool(data.get("remove_image", False))
        photo_file = None

    try:
        price = int(price_raw)
        stock = int(stock_raw)
    except (TypeError, ValueError):
        return jsonify({"error": "Harga dan jumlah porsi harus berupa angka bulat."}), 400

    new_image_path = None
    if photo_file and photo_file.filename:
        new_image_path, img_err = save_uploaded_image(photo_file, "foods")
        if img_err:
            return jsonify({"error": img_err}), 400

    updated, err = update_food(
        food_id=food_id,
        canteen_id=g.user["canteen_id"],
        food_name=food_name,
        price=price,
        stock=stock,
        category=category,
        image_path=new_image_path,
        remove_image=remove_image,
    )
    if err:
        if new_image_path:
            delete_uploaded_image(new_image_path)
        return jsonify({"error": err}), 400
    return jsonify({"message": f"Menu {updated['food_name']} berhasil diperbarui.", "food": updated})


@api_bp.route("/mitra/foods/<int:food_id>", methods=["DELETE"])
@api_bp.route("/mitra/foods/<int:food_id>/delete", methods=["POST"])
@role_required("Mitra Kantin")
def api_mitra_delete_food(food_id):
    ok, err = delete_food(food_id, g.user["canteen_id"])
    if not ok:
        return jsonify({"error": err}), 404
    return jsonify({"message": "Menu berhasil dihapus."})


@api_bp.route("/mitra/reports", methods=["GET"])
@role_required("Mitra Kantin")
def api_mitra_reports():
    period = request.args.get("period", "7")
    report = get_mitra_sales_report(g.user["canteen_id"], period_days=period)
    return jsonify(report)


# ============================================================================
# MANAJEMEN PENGGUNA & LOG AKTIVITAS (Administrator)
# ============================================================================

@api_bp.route("/admin/users", methods=["GET"])
@role_required("Admin")
def api_admin_list_users():
    users = list_users(
        query=request.args.get("q", ""),
        role=request.args.get("role", ""),
        status=request.args.get("status", ""),
        canteen_id=request.args.get("canteen_id", ""),
    )
    return jsonify({"users": users, "count": len(users)})


@api_bp.route("/admin/users/<int:user_id>", methods=["GET"])
@role_required("Admin")
def api_admin_get_user(user_id):
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "Pengguna tidak ditemukan."}), 404
    return jsonify({"user": user})


@api_bp.route("/admin/users", methods=["POST"])
@role_required("Admin")
def api_admin_create_user():
    data = request.get_json(silent=True) or {}
    user, err, status = create_user(
        name=data.get("name", ""),
        email=data.get("email", ""),
        role=data.get("role", ""),
        phone_number=data.get("phone_number", ""),
        canteen_id=data.get("canteen_id"),
        actor=g.user,
    )
    if err:
        return jsonify({"error": err}), status
    return jsonify({"message": f"Akun {user['name']} ({user['role']}) berhasil ditambahkan.", "user": user}), 201


@api_bp.route("/admin/users/<int:user_id>/edit", methods=["POST"])
@role_required("Admin")
def api_admin_edit_user(user_id):
    data = request.get_json(silent=True) or {}
    user, err, status = update_user(
        user_id=user_id,
        name=data.get("name", ""),
        email=data.get("email", ""),
        role=data.get("role", ""),
        phone_number=data.get("phone_number", ""),
        canteen_id=data.get("canteen_id"),
        actor=g.user,
    )
    if err:
        return jsonify({"error": err}), status
    return jsonify({"message": f"Data pengguna {user['name']} berhasil diperbarui.", "user": user}), 200


@api_bp.route("/admin/users/<int:user_id>/status", methods=["POST"])
@role_required("Admin")
def api_admin_toggle_user_status(user_id):
    data = request.get_json(silent=True) or {}
    if "is_active" not in data:
        return jsonify({"error": "Parameter is_active wajib disertakan."}), 400
    user, err, status = set_user_active_status(
        user_id=user_id,
        is_active=data.get("is_active"),
        actor=g.user,
    )
    if err:
        return jsonify({"error": err}), status
    state_text = "diaktifkan" if user["is_active"] else "dinonaktifkan"
    return jsonify({"message": f"Akun {user['name']} berhasil {state_text}.", "user": user}), 200


@api_bp.route("/admin/users/<int:user_id>", methods=["DELETE"])
@api_bp.route("/admin/users/<int:user_id>/delete", methods=["POST"])
@role_required("Admin")
def api_admin_delete_user(user_id):
    ok, err, status = delete_user(user_id=user_id, actor=g.user)
    if not ok:
        return jsonify({"error": err}), status
    return jsonify({"message": "Akun pengguna berhasil dihapus."}), 200


@api_bp.route("/admin/activity-logs", methods=["GET"])
@role_required("Admin")
def api_admin_activity_logs():
    data = list_activity_logs(
        query=request.args.get("q", ""),
        category=request.args.get("category", ""),
        actor_role=request.args.get("actor_role", ""),
        date_from=request.args.get("date_from", ""),
        date_to=request.args.get("date_to", ""),
        page=request.args.get("page", 1, type=int),
        per_page=request.args.get("per_page", 25, type=int),
    )
    return jsonify(data)
