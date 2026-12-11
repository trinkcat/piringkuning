"""
Rute Ubah Profil untuk Mahasiswa & Mitra Kantin (PRD FR-06, §17.7).
"""

from flask import Blueprint, flash, g, redirect, render_template, request, url_for
from pringku.auth_utils import login_required
from pringku.db import get_db
from pringku.helpers import delete_uploaded_image, save_uploaded_image, validate_phone_number
from pringku.services.activity_log_service import log_activity

profile_bp = Blueprint("profile", __name__)


@profile_bp.route("/profil", methods=["GET", "POST"])
@login_required
def edit_profile():
    errors = {}
    form_data = {
        "name": g.user["name"],
        "phone_number": g.user["phone_number"],
    }
    if g.user["role"] == "Admin":
        back_url = url_for("admin.dashboard")
    elif g.user["role"] == "Mitra Kantin":
        back_url = url_for("mitra.dashboard")
    else:
        back_url = url_for("student.dashboard")

    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        phone = (request.form.get("phone_number") or "").strip()
        remove_photo = request.form.get("remove_photo") == "1"
        photo_file = request.files.get("profile_image")

        form_data = {"name": name, "phone_number": phone}

        if not name:
            errors["name"] = "Nama lengkap wajib diisi."

        phone_ok, phone_result = validate_phone_number(phone)
        if not phone_ok:
            errors["phone_number"] = phone_result

        new_image_path = g.user["profile_image"]
        uploaded_new = None
        if photo_file and photo_file.filename:
            uploaded_new, img_err = save_uploaded_image(photo_file, "profiles")
            if img_err:
                errors["profile_image"] = img_err

        if errors:
            # Jika validasi lain gagal setelah gambar terunggah, hapus file yatim
            if uploaded_new:
                delete_uploaded_image(uploaded_new)
            return render_template(
                "profile/edit.html",
                page_title="Edit Profil",
                active_nav="profile",
                errors=errors,
                form_data=form_data,
                back_url=back_url,
            ), 400

        if uploaded_new:
            delete_uploaded_image(g.user["profile_image"])
            new_image_path = uploaded_new
        elif remove_photo:
            delete_uploaded_image(g.user["profile_image"])
            new_image_path = None

        db = get_db()
        db.execute(
            """
            UPDATE users
            SET name = ?, phone_number = ?, profile_image = ?, updated_at = CURRENT_TIMESTAMP
            WHERE user_id = ?
            """,
            (name, phone_result, new_image_path, g.user["user_id"]),
        )
        log_activity(
            action="PROFILE_UPDATED",
            category="profile",
            description=f"Memperbarui profil ({name} · {phone_result}).",
            target_type="user",
            target_id=g.user["user_id"],
            commit=False,
        )
        db.commit()

        flash("Perubahan profil berhasil disimpan.", "success")
        return redirect(url_for("profile.edit_profile"))

    return render_template(
        "profile/edit.html",
        page_title="Edit Profil",
        active_nav="profile",
        errors=errors,
        form_data=form_data,
        back_url=back_url,
    )
