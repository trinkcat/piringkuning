"""
Rute Halaman Mitra Kantin (PRD FR-30 s/d FR-43).
Seluruh rute dilindungi oleh @role_required('Mitra Kantin') dan membatasi data
hanya untuk kantin milik akun Mitra yang sedang masuk (§6.1.4, NFR-02).
"""

from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from pringku.auth_utils import role_required
from pringku.helpers import delete_uploaded_image, save_uploaded_image
from pringku.services.food_service import create_food, list_canteens, list_foods
from pringku.services.notification_service import (
    create_notification,
    list_notifications,
    mark_all_notifications_read,
)
from pringku.services.order_service import list_mitra_orders
from pringku.services.report_service import get_mitra_dashboard_stats, get_mitra_sales_report

mitra_bp = Blueprint("mitra", __name__, url_prefix="/mitra")


@mitra_bp.route("/beranda")
@role_required("Mitra Kantin")
def dashboard():
    canteen_id = g.user["canteen_id"]
    stats = get_mitra_dashboard_stats(canteen_id)
    foods = list_foods(owner_canteen_id=canteen_id, sort_by="recommended", limit=4)
    recent_orders = list_mitra_orders(canteen_id, limit=5)
    recent_notifications = list_notifications(g.user["user_id"], limit=4)
    return render_template(
        "mitra/dashboard.html",
        page_title="",
        active_nav="beranda",
        show_search=True,
        search_action="/mitra/menu",
        search_query="",
        stats=stats,
        foods=foods,
        recent_orders=recent_orders,
        recent_notifications=recent_notifications,
    )


@mitra_bp.route("/tambah-makanan", methods=["GET", "POST"])
@role_required("Mitra Kantin")
def add_food():
    canteen_id = g.user["canteen_id"]
    canteens = list_canteens()
    errors = {}
    form_data = {
        "canteen_id": str(canteen_id or ""),
        "food_name": "",
        "stock": "5",
        "price": "10000",
        "category": "Makanan",
    }

    if request.method == "POST":
        food_name = (request.form.get("food_name") or "").strip()
        stock_raw = (request.form.get("stock") or "").strip()
        price_raw = (request.form.get("price") or "").strip()
        category = (request.form.get("category") or "").strip()
        photo_file = request.files.get("food_image")

        form_data = {
            "canteen_id": str(canteen_id or ""),
            "food_name": food_name,
            "stock": stock_raw,
            "price": price_raw,
            "category": category,
        }

        if not food_name:
            errors["food_name"] = "Nama makanan wajib diisi."

        try:
            stock = int(stock_raw)
            if stock < 0:
                errors["stock"] = "Jumlah porsi harus bilangan bulat tidak negatif (0 atau lebih)."
        except ValueError:
            stock = 0
            errors["stock"] = "Jumlah porsi harus berupa angka bulat."

        try:
            price = int(price_raw)
            if price <= 0:
                errors["price"] = "Harga harus bilangan bulat positif (lebih dari 0)."
        except ValueError:
            price = 0
            errors["price"] = "Harga harus berupa angka bulat dalam Rupiah."

        if category not in ("Makanan", "Minuman", "Camilan"):
            errors["category"] = "Kategori makanan tidak valid."

        image_path = None
        if photo_file and photo_file.filename:
            image_path, img_err = save_uploaded_image(photo_file, "foods")
            if img_err:
                errors["food_image"] = img_err

        if errors:
            if image_path:
                delete_uploaded_image(image_path)
            return render_template(
                "mitra/add_food.html",
                page_title="Tambah Makanan",
                active_nav="tambah",
                show_search=False,
                canteens=canteens,
                errors=errors,
                form_data=form_data,
            ), 400

        # Keamanan: makanan selalu disimpan ke canteen_id milik Mitra yang terautentikasi (§6.1.4)
        created = create_food(
            canteen_id=canteen_id,
            created_by=g.user["user_id"],
            food_name=food_name,
            price=price,
            stock=stock,
            category=category,
            image_path=image_path,
        )
        create_notification(
            user_id=g.user["user_id"],
            title="Makanan Baru Ditambah",
            message=f"{created['food_name']} ({created['stock']} porsi · {created['price_formatted']}) berhasil ditambahkan ke katalog.",
            notification_type="menu_added",
            commit=True,
        )
        flash(f"{created['food_name']} berhasil ditambahkan ke katalog.", "success")
        return redirect(url_for("mitra.menu"))

    return render_template(
        "mitra/add_food.html",
        page_title="Tambah Makanan",
        active_nav="tambah",
        show_search=False,
        canteens=canteens,
        errors=errors,
        form_data=form_data,
    )


@mitra_bp.route("/menu")
@role_required("Mitra Kantin")
def menu():
    q = request.args.get("q", "").strip()
    foods = list_foods(query=q, owner_canteen_id=g.user["canteen_id"], sort_by="name_asc")
    return render_template(
        "mitra/menu.html",
        page_title="Menu",
        active_nav="menu",
        show_search=False,
        search_query=q,
        foods=foods,
    )


@mitra_bp.route("/pesanan")
@role_required("Mitra Kantin")
def orders():
    status_filter = request.args.get("status", "all")
    order_list = list_mitra_orders(g.user["canteen_id"], status_filter=status_filter)
    return render_template(
        "mitra/orders.html",
        page_title="Detail Pesanan",
        active_nav="pesanan",
        show_search=False,
        active_status=status_filter,
        orders=order_list,
    )


@mitra_bp.route("/laporan")
@role_required("Mitra Kantin")
def reports():
    period = request.args.get("period", "7")
    report = get_mitra_sales_report(g.user["canteen_id"], period_days=period)
    return render_template(
        "mitra/reports.html",
        page_title="Laporan Penjualan",
        active_nav="laporan",
        show_search=False,
        report=report,
    )


@mitra_bp.route("/notifikasi")
@role_required("Mitra Kantin")
def notifications():
    items = list_notifications(g.user["user_id"])
    mark_all_notifications_read(g.user["user_id"])
    return render_template(
        "mitra/notifications.html",
        page_title="Notifikasi",
        active_nav="notifikasi",
        show_search=False,
        notifications=items,
    )
