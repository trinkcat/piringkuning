"""
Layanan Notifikasi (PRD FR-26, FR-40, §11.5).
Semua notifikasi bersumber dari aktivitas nyata di basis data.
"""

from pringku.db import get_db


def create_notification(user_id, title, message, notification_type="info", order_id=None, commit=False):
    """Menambahkan satu notifikasi untuk pengguna tertentu."""
    db = get_db()
    db.execute(
        """
        INSERT INTO notifications (user_id, order_id, title, message, notification_type, is_read)
        VALUES (?, ?, ?, ?, ?, 0)
        """,
        (user_id, order_id, title, message, notification_type),
    )
    if commit:
        db.commit()


def notify_canteen_mitras(canteen_id, title, message, notification_type="order_new", order_id=None, commit=False):
    """Mengirim notifikasi ke semua akun Mitra Kantin yang terdaftar pada canteen_id tersebut."""
    db = get_db()
    mitras = db.execute(
        "SELECT user_id FROM users WHERE role = 'Mitra Kantin' AND canteen_id = ?",
        (canteen_id,),
    ).fetchall()
    for m in mitras:
        create_notification(
            user_id=m["user_id"],
            title=title,
            message=message,
            notification_type=notification_type,
            order_id=order_id,
            commit=False,
        )
    if commit:
        db.commit()


def list_notifications(user_id, limit=50):
    """Mengambil daftar notifikasi pengguna dari yang terbaru."""
    db = get_db()
    rows = db.execute(
        """
        SELECT *
        FROM notifications
        WHERE user_id = ?
        ORDER BY created_at DESC, notification_id DESC
        LIMIT ?
        """,
        (user_id, limit),
    ).fetchall()
    return [dict(r) for r in rows]


def count_unread_notifications(user_id):
    """Menghitung jumlah notifikasi yang belum dibaca."""
    db = get_db()
    row = db.execute(
        "SELECT COUNT(*) AS cnt FROM notifications WHERE user_id = ? AND is_read = 0",
        (user_id,),
    ).fetchone()
    return row["cnt"] if row else 0


def mark_all_notifications_read(user_id):
    """Menandai seluruh notifikasi pengguna sebagai sudah dibaca."""
    db = get_db()
    db.execute(
        "UPDATE notifications SET is_read = 1 WHERE user_id = ? AND is_read = 0",
        (user_id,),
    )
    db.commit()
