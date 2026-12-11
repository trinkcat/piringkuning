"""
Utilitas autentikasi dan otorisasi berbasis peran (Role-Based Access Control).

Seluruh pengecekan hak akses dilakukan di sisi backend terhadap data akun
di basis data SQLite, bukan sekadar menyembunyikan menu pada antarmuka (NFR-02).
"""

from functools import wraps
from flask import abort, g, jsonify, redirect, request, session, url_for
from pringku.db import get_db


def load_current_user():
    """Memuat pengguna yang sedang masuk ke flask.g.user dari session."""
    user_id = session.get("user_id")
    if not user_id:
        g.user = None
        return None

    db = get_db()
    row = db.execute(
        """
        SELECT u.*, k.canteen_name, k.location_label
        FROM users u
        LEFT JOIN kantins k ON k.canteen_id = u.canteen_id
        WHERE u.user_id = ?
        """,
        (user_id,),
    ).fetchone()

    if row is None or not row["is_active"]:
        session.clear()
        g.user = None
        return None

    g.user = dict(row)
    return None


def _is_api_request():
    return request.path.startswith("/api/") or request.accept_mimetypes.best == "application/json"


def login_required(view):
    """Mewajibkan pengguna sudah terautentikasi sebelum mengakses rute."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            if _is_api_request():
                return jsonify({"error": "Silakan masuk terlebih dahulu."}), 401
            return redirect(url_for("auth.landing"))
        return view(*args, **kwargs)

    return wrapped


def role_required(allowed_role):
    """
    Memastikan pengguna memiliki peran yang sesuai di basis data.
    Jika peran tidak cocok, backend mengembalikan 403 Forbidden (NFR-02, §17.1).
    """

    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.user is None:
                if _is_api_request():
                    return jsonify({"error": "Silakan masuk terlebih dahulu."}), 401
                return redirect(url_for("auth.landing"))
            if g.user["role"] != allowed_role:
                if _is_api_request():
                    return jsonify({"error": "Anda tidak memiliki hak akses untuk fitur ini."}), 403
                abort(403)
            return view(*args, **kwargs)

        return wrapped

    return decorator
