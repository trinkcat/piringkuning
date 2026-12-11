"""
Rute Halaman Awal & Autentikasi (PRD FR-01 s/d FR-05, §2.3, §16.16).

Mode demo lokal (`DEMO_MODE=true`) dipisahkan secara tegas dari integrasi
autentikasi SSO UI dan Google OAuth produksi. Peran pengguna selalu diverifikasi
terhadap kolom `users.role` di basis data SQLite.
"""

from flask import Blueprint, current_app, flash, g, redirect, render_template, request, session, url_for
from pringku.db import get_db
from pringku.services.activity_log_service import log_activity

auth_bp = Blueprint("auth", __name__)


def _redirect_to_role_home(user):
    if user["role"] == "Admin":
        return redirect(url_for("admin.dashboard"))
    if user["role"] == "Mitra Kantin":
        return redirect(url_for("mitra.dashboard"))
    return redirect(url_for("student.dashboard"))


@auth_bp.route("/")
def landing():
    """Halaman awal pemilihan peran (FR-01)."""
    if g.user:
        return _redirect_to_role_home(g.user)
    return render_template("auth/landing.html")


@auth_bp.route("/login/mahasiswa", methods=["GET", "POST"])
def login_mahasiswa():
    """Halaman dan proses login jalur Mahasiswa melalui SSO UI (FR-02, FR-03)."""
    if g.user:
        return _redirect_to_role_home(g.user)

    db = get_db()
    demo_accounts = db.execute(
        "SELECT user_id, name, email, is_active FROM users WHERE role = 'Mahasiswa' ORDER BY user_id ASC"
    ).fetchall()

    if request.method == "POST":
        if not current_app.config["DEMO_MODE"]:
            flash(
                "Integrasi SSO UI produksi belum dikonfigurasi. Aktifkan DEMO_MODE=true untuk pengujian lokal.",
                "error",
            )
            return render_template(
                "auth/login.html",
                role_key="mahasiswa",
                role_label="Mahasiswa",
                provider_label="SSO UI",
                demo_accounts=demo_accounts,
            ), 503

        selected_id = request.form.get("user_id")
        if selected_id:
            user = db.execute(
                "SELECT * FROM users WHERE user_id = ? AND role = 'Mahasiswa'",
                (selected_id,),
            ).fetchone()
        else:
            user = db.execute(
                "SELECT * FROM users WHERE role = 'Mahasiswa' AND is_active = 1 ORDER BY user_id ASC LIMIT 1"
            ).fetchone()

        if not user:
            flash("Akun Mahasiswa tidak terdaftar atau tidak memiliki hak akses Mahasiswa.", "error")
            return redirect(url_for("auth.login_mahasiswa"))

        if not user["is_active"]:
            log_activity(
                action="LOGIN_BLOCKED",
                category="auth",
                description=f"Percobaan masuk ditolak karena akun Mahasiswa {user['name']} ({user['email']}) berstatus nonaktif.",
                actor=dict(user),
                target_type="user",
                target_id=user["user_id"],
            )
            flash("Akun Anda sedang dinonaktifkan oleh administrator. Silakan hubungi admin.", "error")
            return redirect(url_for("auth.login_mahasiswa"))

        session.clear()
        session["user_id"] = user["user_id"]
        log_activity(
            action="LOGIN",
            category="auth",
            description=f"Masuk ke sistem sebagai Mahasiswa melalui {user['auth_provider']}.",
            actor=dict(user),
            target_type="user",
            target_id=user["user_id"],
        )
        flash(f"Selamat datang, {user['name']}!", "success")
        return redirect(url_for("student.dashboard"))

    return render_template(
        "auth/login.html",
        role_key="mahasiswa",
        role_label="Mahasiswa",
        provider_label="SSO UI",
        demo_accounts=demo_accounts,
    )


@auth_bp.route("/login/mitra", methods=["GET", "POST"])
def login_mitra():
    """Halaman dan proses login jalur Mitra Kantin melalui Google (FR-02, FR-04)."""
    if g.user:
        return _redirect_to_role_home(g.user)

    db = get_db()
    demo_accounts = db.execute(
        """
        SELECT u.user_id, u.name, u.email, u.is_active, k.location_label
        FROM users u
        LEFT JOIN kantins k ON k.canteen_id = u.canteen_id
        WHERE u.role = 'Mitra Kantin'
        ORDER BY u.user_id ASC
        """
    ).fetchall()

    if request.method == "POST":
        if not current_app.config["DEMO_MODE"]:
            flash(
                "Integrasi Google OAuth produksi belum dikonfigurasi. Aktifkan DEMO_MODE=true untuk pengujian lokal.",
                "error",
            )
            return render_template(
                "auth/login.html",
                role_key="mitra",
                role_label="Mitra Kantin",
                provider_label="Google",
                demo_accounts=demo_accounts,
            ), 503

        selected_id = request.form.get("user_id")
        if selected_id:
            user = db.execute(
                "SELECT * FROM users WHERE user_id = ? AND role = 'Mitra Kantin'",
                (selected_id,),
            ).fetchone()
        else:
            user = db.execute(
                "SELECT * FROM users WHERE role = 'Mitra Kantin' AND is_active = 1 ORDER BY user_id ASC LIMIT 1"
            ).fetchone()

        if not user:
            flash("Akun tersebut tidak terdaftar sebagai Mitra Kantin.", "error")
            return redirect(url_for("auth.login_mitra"))

        if not user["is_active"]:
            log_activity(
                action="LOGIN_BLOCKED",
                category="auth",
                description=f"Percobaan masuk ditolak karena akun Mitra Kantin {user['name']} ({user['email']}) berstatus nonaktif.",
                actor=dict(user),
                target_type="user",
                target_id=user["user_id"],
            )
            flash("Akun Anda sedang dinonaktifkan oleh administrator. Silakan hubungi admin.", "error")
            return redirect(url_for("auth.login_mitra"))

        session.clear()
        session["user_id"] = user["user_id"]
        log_activity(
            action="LOGIN",
            category="auth",
            description=f"Masuk ke sistem sebagai Mitra Kantin melalui {user['auth_provider']}.",
            actor=dict(user),
            target_type="user",
            target_id=user["user_id"],
        )
        flash(f"Selamat datang, {user['name']}!", "success")
        return redirect(url_for("mitra.dashboard"))

    return render_template(
        "auth/login.html",
        role_key="mitra",
        role_label="Mitra Kantin",
        provider_label="Google",
        demo_accounts=demo_accounts,
    )


@auth_bp.route("/login/admin", methods=["GET", "POST"])
def login_admin():
    """Halaman dan proses login jalur Administrator sistem."""
    if g.user:
        return _redirect_to_role_home(g.user)

    db = get_db()
    demo_accounts = db.execute(
        "SELECT user_id, name, email, is_active FROM users WHERE role = 'Admin' ORDER BY user_id ASC"
    ).fetchall()

    if request.method == "POST":
        if not current_app.config["DEMO_MODE"]:
            flash(
                "Autentikasi Administrator produksi belum dikonfigurasi. Aktifkan DEMO_MODE=true untuk pengujian lokal.",
                "error",
            )
            return render_template(
                "auth/login.html",
                role_key="admin",
                role_label="Administrator",
                provider_label="Akun Admin",
                demo_accounts=demo_accounts,
            ), 503

        selected_id = request.form.get("user_id")
        if selected_id:
            user = db.execute(
                "SELECT * FROM users WHERE user_id = ? AND role = 'Admin'",
                (selected_id,),
            ).fetchone()
        else:
            user = db.execute(
                "SELECT * FROM users WHERE role = 'Admin' AND is_active = 1 ORDER BY user_id ASC LIMIT 1"
            ).fetchone()

        if not user:
            flash("Akun tersebut tidak memiliki hak akses Administrator.", "error")
            return redirect(url_for("auth.login_admin"))

        if not user["is_active"]:
            flash("Akun Administrator sedang dinonaktifkan.", "error")
            return redirect(url_for("auth.login_admin"))

        session.clear()
        session["user_id"] = user["user_id"]
        log_activity(
            action="LOGIN",
            category="auth",
            description="Masuk ke Dasbor Administrator PringKu.",
            actor=dict(user),
            target_type="user",
            target_id=user["user_id"],
        )
        flash(f"Selamat datang, {user['name']}!", "success")
        return redirect(url_for("admin.dashboard"))

    return render_template(
        "auth/login.html",
        role_key="admin",
        role_label="Administrator",
        provider_label="Akun Admin",
        demo_accounts=demo_accounts,
    )


@auth_bp.route("/logout", methods=["POST", "GET"])
def logout():
    """Mengakhiri sesi pengguna dan kembali ke halaman awal."""
    if g.user:
        log_activity(
            action="LOGOUT",
            category="auth",
            description=f"Keluar dari sistem ({g.user['role']}).",
            actor=g.user,
            target_type="user",
            target_id=g.user["user_id"],
        )
    session.clear()
    flash("Anda telah keluar dari PringKu.", "success")
    return redirect(url_for("auth.landing"))
