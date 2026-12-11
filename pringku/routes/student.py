"""
Rute Halaman Mahasiswa (PRD FR-08 s/d FR-29).
Seluruh rute dilindungi oleh @role_required('Mahasiswa').
"""

from flask import Blueprint, g, render_template, request
from pringku.auth_utils import role_required
from pringku.services.food_service import (
    get_student_smart_recommendation,
    list_canteens,
    list_foods,
)
from pringku.services.notification_service import list_notifications, mark_all_notifications_read
from pringku.services.order_service import get_cart_summary, list_student_orders
from pringku.services.report_service import get_student_dashboard_stats

student_bp = Blueprint("student", __name__, url_prefix="/mahasiswa")


@student_bp.route("/beranda")
@role_required("Mahasiswa")
def dashboard():
    category = request.args.get("category", "Semua")
    foods = list_foods(category=category, sort_by="recommended", limit=8)
    recommendation = get_student_smart_recommendation(g.user["user_id"])
    stats = get_student_dashboard_stats(g.user["user_id"])
    return render_template(
        "student/dashboard.html",
        page_title="",
        active_nav="beranda",
        show_search=True,
        search_action="/mahasiswa/jelajahi",
        search_query="",
        active_category=category,
        foods=foods,
        recommendation=recommendation,
        stats=stats,
    )


@student_bp.route("/jelajahi")
@role_required("Mahasiswa")
def explore():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "")
    canteen_id = request.args.get("canteen_id", "")
    price_range = request.args.get("price_range", "")
    availability = request.args.get("availability", "")
    sort_by = request.args.get("sort_by", "recommended")

    foods = list_foods(
        query=q,
        category=category,
        canteen_id=canteen_id,
        price_range=price_range,
        availability=availability,
        sort_by=sort_by,
    )
    canteens = list_canteens()
    return render_template(
        "student/explore.html",
        page_title="",
        active_nav="jelajahi",
        show_search=True,
        search_action="/mahasiswa/jelajahi",
        search_query=q,
        foods=foods,
        canteens=canteens,
        filters={
            "q": q,
            "category": category,
            "canteen_id": canteen_id,
            "price_range": price_range,
            "availability": availability,
            "sort_by": sort_by,
        },
    )


@student_bp.route("/keranjang")
@role_required("Mahasiswa")
def cart():
    cart_data = get_cart_summary(g.user["user_id"])
    return render_template(
        "student/cart.html",
        page_title="Keranjang",
        active_nav="keranjang",
        show_search=False,
        cart=cart_data,
    )


@student_bp.route("/pesanan")
@role_required("Mahasiswa")
def orders():
    tab = request.args.get("tab", "all")
    if tab not in ("all", "pickup", "completed", "cancelled"):
        tab = "all"
    order_list = list_student_orders(g.user["user_id"], filter_tab=tab)
    return render_template(
        "student/orders.html",
        page_title="Pesanan Saya",
        active_nav="pesanan",
        show_search=False,
        active_tab=tab,
        orders=order_list,
    )


@student_bp.route("/notifikasi")
@role_required("Mahasiswa")
def notifications():
    items = list_notifications(g.user["user_id"])
    mark_all_notifications_read(g.user["user_id"])
    return render_template(
        "student/notifications.html",
        page_title="Notifikasi",
        active_nav="notifikasi",
        show_search=False,
        notifications=items,
    )
