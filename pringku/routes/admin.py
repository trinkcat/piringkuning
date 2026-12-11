"""
Rute Halaman Administrator Sistem PringKu.

Seluruh rute dilindungi oleh @role_required('Admin'):
- Beranda Admin: ringkasan statistik sistem, pengguna terbaru, dan aktivitas terbaru.
- Kelola Pengguna: manajemen akun Mahasiswa dan Mitra Kantin (tambah, ubah, aktif/nonaktif, hapus).
- Log Aktivitas Sistem: pencarian, penyaringan, paginasi, dan ekspor CSV log aktivitas.
"""

import csv
import io
from flask import Blueprint, Response, render_template, request
from pringku.auth_utils import role_required
from pringku.services.activity_log_service import (
    ACTIVITY_CATEGORY_META,
    get_activity_summary,
    get_recent_activity_logs,
    list_activity_logs,
    list_all_matching_logs_for_export,
)
from pringku.services.admin_service import get_admin_dashboard_stats, list_users
from pringku.services.food_service import list_canteens

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/beranda")
@role_required("Admin")
def dashboard():
    stats = get_admin_dashboard_stats()
    recent_users = list_users(limit=6)
    recent_logs = get_recent_activity_logs(limit=8)
    activity_summary = get_activity_summary()
    canteens = list_canteens()
    return render_template(
        "admin/dashboard.html",
        page_title="",
        active_nav="beranda",
        show_search=True,
        search_action="/admin/pengguna",
        search_placeholder="Cari nama, email, atau kantin pengguna...",
        search_query="",
        stats=stats,
        recent_users=recent_users,
        recent_logs=recent_logs,
        activity_summary=activity_summary,
        canteens=canteens,
    )


@admin_bp.route("/pengguna")
@role_required("Admin")
def users():
    q = request.args.get("q", "").strip()
    role = request.args.get("role", "").strip()
    status = request.args.get("status", "").strip()
    canteen_id = request.args.get("canteen_id", "").strip()

    user_list = list_users(
        query=q,
        role=role,
        status=status,
        canteen_id=canteen_id,
    )
    stats = get_admin_dashboard_stats()
    canteens = list_canteens()

    return render_template(
        "admin/users.html",
        page_title="Kelola Pengguna",
        active_nav="pengguna",
        show_search=False,
        users=user_list,
        stats=stats,
        canteens=canteens,
        filters={
            "q": q,
            "role": role,
            "status": status,
            "canteen_id": canteen_id,
        },
    )


@admin_bp.route("/log-aktivitas")
@role_required("Admin")
def activity_logs():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    actor_role = request.args.get("actor_role", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()
    page = request.args.get("page", 1, type=int)

    log_data = list_activity_logs(
        query=q,
        category=category,
        actor_role=actor_role,
        date_from=date_from,
        date_to=date_to,
        page=page,
        per_page=20,
    )
    summary = get_activity_summary()

    return render_template(
        "admin/logs.html",
        page_title="Log Aktivitas Sistem",
        active_nav="logs",
        show_search=False,
        log_data=log_data,
        summary=summary,
        categories=ACTIVITY_CATEGORY_META,
        filters={
            "q": q,
            "category": category,
            "actor_role": actor_role,
            "date_from": date_from,
            "date_to": date_to,
        },
    )


@admin_bp.route("/log-aktivitas/export")
@role_required("Admin")
def export_activity_logs():
    q = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    actor_role = request.args.get("actor_role", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()

    items = list_all_matching_logs_for_export(
        query=q,
        category=category,
        actor_role=actor_role,
        date_from=date_from,
        date_to=date_to,
    )

    buf = io.StringIO()
    buf.write("\ufeff")  # UTF-8 BOM agar terbaca rapi di Excel
    writer = csv.writer(buf)
    writer.writerow(
        ["ID Log", "Waktu", "Aktor", "Peran", "Kategori", "Aksi", "Target", "Deskripsi", "Alamat IP"]
    )
    for item in items:
        target = f"{item['target_type']}:{item['target_id']}" if item.get("target_id") else "-"
        writer.writerow(
            [
                item["log_id"],
                item["created_at"],
                item["actor_name"],
                item["actor_role"],
                item["category_meta"]["label"],
                item["action_label"],
                target,
                item["description"],
                item.get("ip_address") or "-",
            ]
        )

    return Response(
        buf.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=pringku_log_aktivitas.csv"},
    )
