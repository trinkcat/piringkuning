"""
Layanan Pencatatan dan Kueri Log Aktivitas Sistem untuk Dasbor Admin PringKu.

Mencatat aktivitas penting di seluruh aplikasi (autentikasi, manajemen pengguna,
pengelolaan menu, transaksi pesanan, perubahan profil, dan peristiwa sistem)
ke tabel `activity_logs` pada SQLite.
"""

from datetime import datetime
from flask import g, has_request_context, request
from pringku.db import get_db

ACTIVITY_CATEGORY_META = {
    "auth": {"label": "Autentikasi", "badge_class": "log-cat-auth"},
    "user": {"label": "Pengguna", "badge_class": "log-cat-user"},
    "menu": {"label": "Menu", "badge_class": "log-cat-menu"},
    "order": {"label": "Pesanan", "badge_class": "log-cat-order"},
    "profile": {"label": "Profil", "badge_class": "log-cat-profile"},
    "system": {"label": "Sistem", "badge_class": "log-cat-system"},
}

ACTION_LABELS = {
    "LOGIN": "Masuk Sistem",
    "LOGIN_BLOCKED": "Login Ditolak",
    "LOGOUT": "Keluar Sistem",
    "PROFILE_UPDATED": "Ubah Profil",
    "FOOD_CREATED": "Tambah Menu",
    "FOOD_UPDATED": "Ubah Menu / Stok",
    "FOOD_DELETED": "Hapus Menu",
    "ORDER_CREATED": "Buat Pesanan",
    "ORDER_CANCELLED": "Batalkan Pesanan",
    "ORDER_PICKUP_CONFIRMED": "Konfirmasi Pengambilan",
    "ORDER_STATUS_UPDATED": "Ubah Status Pesanan",
    "ORDER_MARKED_PAID": "Konfirmasi Bayar Tunai",
    "USER_CREATED": "Tambah Pengguna",
    "USER_UPDATED": "Ubah Data Pengguna",
    "USER_STATUS_CHANGED": "Ubah Status Akun",
    "USER_DELETED": "Hapus Pengguna",
    "SYSTEM_INIT": "Inisialisasi Sistem",
}


def _enrich_log(row):
    item = dict(row)
    cat_meta = ACTIVITY_CATEGORY_META.get(
        item["category"],
        {"label": item["category"].title(), "badge_class": "log-cat-system"},
    )
    item["category_meta"] = cat_meta
    item["action_label"] = ACTION_LABELS.get(item["action"], item["action"])
    return item


def log_activity(
    action,
    category,
    description,
    actor=None,
    target_type=None,
    target_id=None,
    commit=True,
):
    """
    Mencatat satu entri log aktivitas ke tabel `activity_logs`.
    Jika `actor` tidak diberikan, secara otomatis menggunakan `flask.g.user`.
    """
    if category not in ACTIVITY_CATEGORY_META:
        category = "system"

    resolved_actor = actor
    if resolved_actor is None and has_request_context():
        resolved_actor = getattr(g, "user", None)

    if resolved_actor:
        actor_id = resolved_actor.get("user_id") if isinstance(resolved_actor, dict) else resolved_actor["user_id"]
        actor_name = resolved_actor.get("name") if isinstance(resolved_actor, dict) else resolved_actor["name"]
        actor_role = resolved_actor.get("role") if isinstance(resolved_actor, dict) else resolved_actor["role"]
    else:
        actor_id = None
        actor_name = "Sistem"
        actor_role = "Sistem"

    ip_address = ""
    if has_request_context():
        forwarded = (request.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        ip_address = forwarded or (request.remote_addr or "")

    db = get_db()
    db.execute(
        """
        INSERT INTO activity_logs (
            actor_id, actor_name, actor_role, action, category,
            target_type, target_id, description, ip_address
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            actor_id,
            actor_name,
            actor_role,
            action,
            category,
            target_type,
            str(target_id) if target_id is not None else None,
            description,
            ip_address,
        ),
    )
    if commit:
        db.commit()


def _build_log_filters(query="", category="", actor_role="", date_from="", date_to=""):
    conditions = []
    params = []

    q = (query or "").strip()
    if q:
        like_q = f"%{q}%"
        conditions.append(
            "(LOWER(actor_name) LIKE LOWER(?) OR LOWER(description) LIKE LOWER(?) "
            "OR LOWER(action) LIKE LOWER(?) OR LOWER(COALESCE(target_id, '')) LIKE LOWER(?))"
        )
        params.extend([like_q, like_q, like_q, like_q])

    cat = (category or "").strip()
    if cat and cat in ACTIVITY_CATEGORY_META:
        conditions.append("category = ?")
        params.append(cat)

    role = (actor_role or "").strip()
    if role in ("Mahasiswa", "Mitra Kantin", "Admin", "Sistem"):
        conditions.append("actor_role = ?")
        params.append(role)

    d_from = (date_from or "").strip()
    if d_from:
        conditions.append("date(created_at) >= ?")
        params.append(d_from)

    d_to = (date_to or "").strip()
    if d_to:
        conditions.append("date(created_at) <= ?")
        params.append(d_to)

    where_sql = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return where_sql, params


def list_activity_logs(
    query="",
    category="",
    actor_role="",
    date_from="",
    date_to="",
    page=1,
    per_page=25,
):
    """Mengambil log aktivitas sistem dengan penyaringan dan paginasi."""
    db = get_db()
    where_sql, params = _build_log_filters(
        query=query,
        category=category,
        actor_role=actor_role,
        date_from=date_from,
        date_to=date_to,
    )

    page = max(1, int(page or 1))
    per_page = max(1, min(100, int(per_page or 25)))

    total = db.execute(
        f"SELECT COUNT(*) AS cnt FROM activity_logs {where_sql}",
        params,
    ).fetchone()["cnt"]
    total_pages = max(1, (total + per_page - 1) // per_page)
    if page > total_pages:
        page = total_pages
    offset = (page - 1) * per_page

    rows = db.execute(
        f"""
        SELECT *
        FROM activity_logs
        {where_sql}
        ORDER BY created_at DESC, log_id DESC
        LIMIT ? OFFSET ?
        """,
        params + [per_page, offset],
    ).fetchall()

    return {
        "items": [_enrich_log(r) for r in rows],
        "total": int(total),
        "page": page,
        "per_page": per_page,
        "total_pages": total_pages,
    }


def list_all_matching_logs_for_export(
    query="",
    category="",
    actor_role="",
    date_from="",
    date_to="",
    limit=2000,
):
    """Mengambil daftar log sesuai filter untuk ekspor CSV."""
    db = get_db()
    where_sql, params = _build_log_filters(
        query=query,
        category=category,
        actor_role=actor_role,
        date_from=date_from,
        date_to=date_to,
    )
    rows = db.execute(
        f"""
        SELECT *
        FROM activity_logs
        {where_sql}
        ORDER BY created_at DESC, log_id DESC
        LIMIT ?
        """,
        params + [int(limit)],
    ).fetchall()
    return [_enrich_log(r) for r in rows]


def get_recent_activity_logs(limit=8):
    """Mengambil log aktivitas terbaru untuk panel ringkasan Dasbor Admin."""
    db = get_db()
    rows = db.execute(
        """
        SELECT *
        FROM activity_logs
        ORDER BY created_at DESC, log_id DESC
        LIMIT ?
        """,
        (int(limit),),
    ).fetchall()
    return [_enrich_log(r) for r in rows]


def get_activity_summary():
    """Ringkasan jumlah log aktivitas hari ini dan total keseluruhan."""
    db = get_db()
    today_str = datetime.now().strftime("%Y-%m-%d")
    total = db.execute("SELECT COUNT(*) AS cnt FROM activity_logs").fetchone()["cnt"]
    today_count = db.execute(
        "SELECT COUNT(*) AS cnt FROM activity_logs WHERE date(created_at) = ?",
        (today_str,),
    ).fetchone()["cnt"]
    cat_rows = db.execute(
        "SELECT category, COUNT(*) AS cnt FROM activity_logs GROUP BY category"
    ).fetchall()
    by_category = {r["category"]: int(r["cnt"]) for r in cat_rows}
    return {
        "total_logs": int(total),
        "logs_today": int(today_count),
        "by_category": by_category,
    }
