"""Pengujian Ubah Profil, Validasi Telepon, dan Unggah/Hapus Foto (PRD §17.7)."""

from tests.conftest import login_as_student, make_test_png_bytes


def test_profile_validation_and_photo_lifecycle(client, db_conn):
    uid = login_as_student(client, db_conn)

    # Nama kosong & telepon tidak valid ditolak
    bad = client.post(
        "/profil",
        data={"name": "", "phone_number": "1234"},
        content_type="multipart/form-data",
    )
    assert bad.status_code == 400

    bad_chars = client.post(
        "/profil",
        data={"name": "Budi", "phone_number": "0812ABCD5678"},
        content_type="multipart/form-data",
    )
    assert bad_chars.status_code == 400

    # Format valid dengan '+' dan tanda hubung + unggah foto PNG
    ok = client.post(
        "/profil",
        data={
            "name": "Budi Santoso",
            "phone_number": "+62 812-3456-7890",
            "profile_image": (make_test_png_bytes(), "avatar.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert ok.status_code == 302

    user = db_conn.execute("SELECT * FROM users WHERE user_id = ?", (uid,)).fetchone()
    assert user["name"] == "Budi Santoso"
    assert user["phone_number"] == "+62 812-3456-7890"
    assert user["profile_image"].startswith("uploads/profiles/")

    # Hapus foto profil
    rm = client.post(
        "/profil",
        data={"name": "Budi Santoso", "phone_number": "081234567890", "remove_photo": "1"},
        content_type="multipart/form-data",
        follow_redirects=False,
    )
    assert rm.status_code == 302
    user2 = db_conn.execute("SELECT profile_image FROM users WHERE user_id = ?", (uid,)).fetchone()
    assert user2["profile_image"] is None
