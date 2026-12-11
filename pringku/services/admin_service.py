"""
Layanan Manajemen Pengguna dan Statistik Platform untuk Dasbor Admin PringKu.

Mengelola akun Mahasiswa dan Mitra Kantin (tambah, ubah, aktifkan/nonaktifkan, hapus)
serta menyediakan metrik ringkasan sistem dengan pencatatan audit otomatis.
"""

import re
import uuid
from datetime import datetime
from pringku.db import get_db
from pringku.helpers import delete_uploaded_image, format_rupiah, validate_phone_number
from pringku.services.activity_log_service import log_activity

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MANAGED_ROLES = ("Mahasiswa", "Mitra Kantin")


def _enrich_user(row):
    item = dict(row)
    item["is_active"] = bool(item["is_active"])
    item["is_protected"] = item["role"] == "Admin"
    if item["role"] == "Mahasiswa":
        item["role_badge_class"] = "role-student"
    elif item["role"] == "Mitra Kantin":
        item["role_badge_class"] = "role-mitra"
    else:
        item["role_badge_class"] = "role-admin"
    return item


def get_admin_dashboard_stats():
    """Statistik ringkasan platform untuk halaman Beranda Admin."""
    db = get_db()
    today_str = datetime.now().strftime("%Y-%m-%d")

    user_counts = db.execute(
        """
        SELECT
            SUM(CASE WHEN role = 'Mahasiswa' THEN 1 ELSE 0 END) AS total_students,
            SUM(CASE WHEN role = 'Mahasiswa' AND is_active = 1 THEN 1 ELSE 0 END) AS active_students,
            SUM(CASE WHEN role = 'Mitra Kantin' THEN 1 ELSE 0 END) AS total_mitras,
            SUM(CASE WHEN role = 'Mitra Kantin' AND is_active = 1 THEN 1 ELSE 0 END) AS active_mitras,
            SUM(CASE WHEN role IN ('Mahasiswa', 'Mitra Kantin') AND is_active = 0 THEN 1 ELSE 0 END) AS inactive_users
        FROM users
        """
    ).fetchone()

    orders_stats = db.execute(
        """
        SELECT
            COUNT(*) AS total_orders,
            SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END) AS completed_orders,
            SUM(CASE WHEN status IN ('Waiting', 'Confirmed', 'Preparing', 'Ready') THEN 1 ELSE 0 END) AS active_orders,
            COALESCE(SUM(CASE WHEN status = 'Completed' THEN total_price ELSE 0 END), 0) AS total_revenue,
            COALESCE(SUM(CASE WHEN status = 'Completed' THEN quantity ELSE 0 END), 0) AS total_portions_saved
        FROM orders
        """
    ).fetchone()

    active_foods = db.execute(
        "SELECT COUNT(*) AS cnt FROM foods WHERE stock > 0"
    ).fetchone()["cnt"]

    total_canteens = db.execute(
        "SELECT COUNT(*) AS cnt FROM kantins"
    ).fetchone()["cnt"]

    logs_today = db.execute(
        "SELECT COUNT(*) AS cnt FROM activity_logs WHERE date(created_at) = ?",
        (today_str,),
    ).fetchone()["cnt"]

    total_logs = db.execute(
        "SELECT COUNT(*) AS cnt FROM activity_logs"
    ).fetchone()["cnt"]

    total_revenue = int(orders_stats["total_revenue"] or 0)

    return {
        "total_students": int(user_counts["total_students"] or 0),
        "active_students": int(user_counts["active_students"] or 0),
        "total_mitras": int(user_counts["total_mitras"] or 0),
        "active_mitras": int(user_counts["active_mitras"] or 0),
        "inactive_users": int(user_counts["inactive_users"] or 0),
        "total_managed_users": int(user_counts["total_students"] or 0) + int(user_counts["total_mitras"] or 0),
        "total_orders": int(orders_stats["total_orders"] or 0),
        "completed_orders": int(orders_stats["completed_orders"] or 0),
        "active_orders": int(orders_stats["active_orders"] or 0),
        "total_revenue": total_revenue,
        "total_revenue_formatted": format_rupiah(total_revenue),
        "total_portions_saved": int(orders_stats["total_portions_saved"] or 0),
        "active_foods": int(active_foods),
        "total_canteens": int(total_canteens),
        "logs_today": int(logs_today),
        "total_logs": int(total_logs),
    }


def get_user_by_id(user_id):
    """Mengambil detail satu akun pengguna beserta nama kantin dan ringkasan aktivitasnya."""
    db = get_db()
    row = db.execute(
        """
        SELECT
            u.*,
            k.canteen_name,
            k.location_label,
            (SELECT COUNT(*) FROM orders o WHERE o.user_id = u.user_id) AS orders_count,
            (SELECT COUNT(*) FROM foods f WHERE f.created_by = u.user_id) AS foods_count
        FROM users u
        LEFT JOIN kantins k ON k.canteen_id = u.canteen_id
        WHERE u.user_id = ?
        """,
        (int(user_id),),
    ).fetchone()
    return _enrich_user(row) if row else None


def list_users(query="", role="", status="", canteen_id="", include_admins=False, limit=None):
    """
    Mengambil daftar pengguna sistem dengan pencarian dan penyaringan.
    Secara default fokus menampilkan pengguna sistem (Mahasiswa & Mitra Kantin),
    dan dapat menyertakan Admin jika diminta.
    """
    db = get_db()
    conditions = []
    params = []

    if not include_admins and role != "Admin":
        conditions.append("u.role IN ('Mahasiswa', 'Mitra Kantin')")

    q = (query or "").strip()
    if q:
        like_q = f"%{q}%"
        conditions.append(
            "(LOWER(u.name) LIKE LOWER(?) OR LOWER(u.email) LIKE LOWER(?) "
            "OR LOWER(u.phone_number) LIKE LOWER(?) OR LOWER(COALESCE(k.canteen_name, '')) LIKE LOWER(?) "
            "OR LOWER(COALESCE(k.location_label, '')) LIKE LOWER(?))"
        )
        params.extend([like_q, like_q, like_q, like_q, like_q])

    r = (role or "").strip()
    if r in ("Mahasiswa", "Mitra Kantin", "Admin"):
        conditions.append("u.role = ?")
        params.append(r)

    st = (status or "").strip().lower()
    if st == "active":
        conditions.append("u.is_active = 1")
    elif st == "inactive":
        conditions.append("u.is_active = 0")

    if canteen_id and str(canteen_id) not in ("all", ""):
        try:
            conditions.append("u.canteen_id = ?")
            params.append(int(canteen_id))
        except ValueError:
            pass

    where_sql = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    limit_sql = f"LIMIT {int(limit)}" if limit else ""

    rows = db.execute(
        f"""
        SELECT
            u.*,
            k.canteen_name,
            k.location_label,
            (SELECT COUNT(*) FROM orders o WHERE o.user_id = u.user_id) AS orders_count,
            (SELECT COUNT(*) FROM foods f WHERE f.created_by = u.user_id) AS foods_count
        FROM users u
        LEFT JOIN kantins k ON k.canteen_id = u.canteen_id
        {where_sql}
        ORDER BY u.created_at DESC, u.user_id DESC
        {limit_sql}
        """,
        params,
    ).fetchall()
    return [_enrich_user(row) for row in rows]


def _validate_user_payload(name, email, role, phone_number, canteen_id, exclude_user_id=None):
    cleaned_name = (name or "").strip()
    cleaned_email = (email or "").strip().lower()
    cleaned_role = (role or "").strip()

    if not cleaned_name:
        return None, "Nama lengkap wajib diisi."
    if not cleaned_email or not EMAIL_RE.match(cleaned_email):
        return None, "Alamat email tidak valid."
    if cleaned_role not in MANAGED_ROLES:
        return None, "Peran pengguna harus Mahasiswa atau Mitra Kantin."

    phone_ok, phone_result = validate_phone_number(phone_number)
    if not phone_ok:
        return None, phone_result

    db = get_db()
    if exclude_user_id is not None:
        dup = db.execute(
            "SELECT user_id FROM users WHERE LOWER(email) = LOWER(?) AND user_id != ?",
            (cleaned_email, int(exclude_user_id)),
        ).fetchone()
    else:
        dup = db.execute(
            "SELECT user_id FROM users WHERE LOWER(email) = LOWER(?)",
            (cleaned_email,),
        ).fetchone()
    if dup:
        return None, "Alamat email tersebut sudah terdaftar pada pengguna lain."

    resolved_canteen_id = None
    if cleaned_role == "Mitra Kantin":
        if not canteen_id:
            return None, "Lokasi kantin wajib dipilih untuk akun Mitra Kantin."
        try:
            cid = int(canteen_id)
        except (TypeError, ValueError):
            return None, "Lokasi kantin tidak valid."
        canteen = db.execute(
            "SELECT canteen_id FROM kantins WHERE canteen_id = ?",
            (cid,),
        ).fetchone()
        if not canteen:
            return None, "Lokasi kantin yang dipilih tidak ditemukan."
        resolved_canteen_id = cid

    auth_provider = "SSO UI" if cleaned_role == "Mahasiswa" else "Google"
    return {
        "name": cleaned_name,
        "email": cleaned_email,
        "role": cleaned_role,
        "phone_number": phone_result,
        "canteen_id": resolved_canteen_id,
        "auth_provider": auth_provider,
    }, None


def create_user(name, email, role, phone_number, canteen_id=None, actor=None):
    """Menambahkan pengguna baru (Mahasiswa atau Mitra Kantin) oleh Admin."""
    validated, err = _validate_user_payload(
        name=name,
        email=email,
        role=role,
        phone_number=phone_number,
        canteen_id=canteen_id,
    )
    if err:
        return None, err, 400

    prefix = "sso" if validated["role"] == "Mahasiswa" else "google"
    provider_uid = f"{prefix}-{uuid.uuid4().hex[:10]}"

    db = get_db()
    cur = db.execute(
        """
        INSERT INTO users (
            name, email, role, phone_number, auth_provider,
            provider_user_id, canteen_id, is_active
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """,
        (
            validated["name"],
            validated["email"],
            validated["role"],
            validated["phone_number"],
            validated["auth_provider"],
            provider_uid,
            validated["canteen_id"],
        ),
    )
    new_user_id = cur.lastrowid

    canteen_note = ""
    if validated["canteen_id"]:
        c_row = db.execute(
            "SELECT location_label FROM kantins WHERE canteen_id = ?",
            (validated["canteen_id"],),
        ).fetchone()
        if c_row:
            canteen_note = f" di kantin {c_row['location_label']}"

    log_activity(
        action="USER_CREATED",
        category="user",
        description=f"Menambahkan akun {validated['role']} baru: {validated['name']} ({validated['email']}){canteen_note}.",
        actor=actor,
        target_type="user",
        target_id=new_user_id,
        commit=False,
    )
    db.commit()
    return get_user_by_id(new_user_id), None, 201


def update_user(user_id, name, email, role, phone_number, canteen_id=None, actor=None):
    """Memperbarui data akun Mahasiswa atau Mitra Kantin oleh Admin."""
    existing = get_user_by_id(user_id)
    if not existing:
        return None, "Pengguna tidak ditemukan.", 404
    if existing["role"] == "Admin":
        return None, "Akun Administrator tidak dapat diubah melalui menu manajemen pengguna.", 403

    validated, err = _validate_user_payload(
        name=name,
        email=email,
        role=role,
        phone_number=phone_number,
        canteen_id=canteen_id,
        exclude_user_id=user_id,
    )
    if err:
        return None, err, 400

    db = get_db()
    db.execute(
        """
        UPDATE users
        SET name = ?, email = ?, role = ?, phone_number = ?,
            auth_provider = ?, canteen_id = ?, updated_at = CURRENT_TIMESTAMP
        WHERE user_id = ?
        """,
        (
            validated["name"],
            validated["email"],
            validated["role"],
            validated["phone_number"],
            validated["auth_provider"],
            validated["canteen_id"],
            int(user_id),
        ),
    )

    changes = []
    if existing["name"] != validated["name"]:
        changes.append(f"nama: {existing['name']} → {validated['name']}")
    if existing["email"].lower() != validated["email"].lower():
        changes.append(f"email: {existing['email']} → {validated['email']}")
    if existing["role"] != validated["role"]:
        changes.append(f"peran: {existing['role']} → {validated['role']}")
    if existing["canteen_id"] != validated["canteen_id"]:
        changes.append("lokasi kantin diperbarui")
    if existing["phone_number"] != validated["phone_number"]:
        changes.append("nomor telepon diperbarui")
    change_summary = "; ".join(changes) if changes else "data disimpan ulang"

    log_activity(
        action="USER_UPDATED",
        category="user",
        description=f"Memperbarui akun {validated['name']} ({validated['email']}): {change_summary}.",
        actor=actor,
        target_type="user",
        target_id=user_id,
        commit=False,
    )
    db.commit()
    return get_user_by_id(user_id), None, 200


def set_user_active_status(user_id, is_active, actor=None):
    """Mengaktifkan atau menonaktifkan akun Mahasiswa / Mitra Kantin."""
    existing = get_user_by_id(user_id)
    if not existing:
        return None, "Pengguna tidak ditemukan.", 404
    if existing["role"] == "Admin":
        return None, "Akun Administrator tidak dapat dinonaktifkan.", 403
    if actor and int(actor["user_id"]) == int(user_id):
        return None, "Anda tidak dapat menonaktifkan akun Anda sendiri.", 400

    active_flag = 1 if bool(is_active) else 0
    db = get_db()
    db.execute(
        "UPDATE users SET is_active = ?, updated_at = CURRENT_TIMESTAMP WHERE user_id = ?",
        (active_flag, int(user_id)),
    )

    status_label = "diaktifkan" if active_flag else "dinonaktifkan"
    log_activity(
        action="USER_STATUS_CHANGED",
        category="user",
        description=f"Akun {existing['role']} {existing['name']} ({existing['email']}) {status_label}.",
        actor=actor,
        target_type="user",
        target_id=user_id,
        commit=False,
    )
    db.commit()
    return get_user_by_id(user_id), None, 200


def delete_user(user_id, actor=None):
    """Menghapus akun Mahasiswa atau Mitra Kantin secara permanen oleh Admin."""
    existing = get_user_by_id(user_id)
    if not existing:
        return False, "Pengguna tidak ditemukan.", 404
    if existing["role"] == "Admin":
        return False, "Akun Administrator tidak dapat dihapus.", 403
    if actor and int(actor["user_id"]) == int(user_id):
        return False, "Anda tidak dapat menghapus akun Anda sendiri.", 400

    db = get_db()
    delete_uploaded_image(existing.get("profile_image"))
    db.execute("DELETE FROM users WHERE user_id = ?", (int(user_id),))

    log_activity(
        action="USER_DELETED",
        category="user",
        description=f"Menghapus akun {existing['role']} {existing['name']} ({existing['email']}) dari sistem.",
        actor=actor,
        target_type="user",
        target_id=user_id,
        commit=False,
    )
    db.commit()
    return True, None, 200
