"""
Utilitas koneksi dan inisialisasi basis data SQLite.
"""

import os
import sqlite3
from pathlib import Path
from flask import current_app, g


def get_db():
    """Mengembalikan koneksi SQLite untuk request saat ini (disimpan di flask.g)."""
    if "db" not in g:
        db_path = current_app.config["DATABASE_PATH"]
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        conn = sqlite3.connect(db_path, detect_types=sqlite3.PARSE_DECLTYPES)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 5000")
        g.db = conn
    return g.db


def close_db(error=None):
    """Menutup koneksi basis data di akhir request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def _migrate_users_table_if_needed(conn):
    """
    Memigrasikan tabel `users` lama (sebelum fitur Admin) secara aman
    agar mendukung peran 'Admin', auth_provider 'Internal', dan kolom `is_active`,
    tanpa kehilangan data yang sudah ada.
    """
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'users'"
    ).fetchone()
    if not row or not row["sql"]:
        return

    table_sql = row["sql"]
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(users)").fetchall()}
    needs_migration = (
        "'Admin'" not in table_sql
        or "'Internal'" not in table_sql
        or "is_active" not in cols
    )
    if not needs_migration:
        return

    has_is_active = "is_active" in cols
    is_active_expr = "is_active" if has_is_active else "1"

    conn.execute("PRAGMA foreign_keys = OFF")
    try:
        conn.execute("BEGIN")
        conn.execute(
            """
            CREATE TABLE users_new (
                user_id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name             TEXT NOT NULL,
                email            TEXT NOT NULL UNIQUE,
                role             TEXT NOT NULL CHECK (role IN ('Mahasiswa', 'Mitra Kantin', 'Admin')),
                phone_number     TEXT NOT NULL DEFAULT '',
                profile_image    TEXT DEFAULT NULL,
                auth_provider    TEXT NOT NULL CHECK (auth_provider IN ('SSO UI', 'Google', 'Internal')),
                provider_user_id TEXT NOT NULL,
                canteen_id       INTEGER DEFAULT NULL,
                is_active        INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
                created_at       DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at       DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (canteen_id) REFERENCES kantins(canteen_id) ON DELETE SET NULL
            )
            """
        )
        conn.execute(
            f"""
            INSERT INTO users_new (
                user_id, name, email, role, phone_number, profile_image,
                auth_provider, provider_user_id, canteen_id, is_active,
                created_at, updated_at
            )
            SELECT
                user_id, name, email, role, phone_number, profile_image,
                auth_provider, provider_user_id, canteen_id, {is_active_expr},
                created_at, updated_at
            FROM users
            """
        )
        conn.execute("DROP TABLE users")
        conn.execute("ALTER TABLE users_new RENAME TO users")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.execute("PRAGMA foreign_keys = ON")


def init_db(app):
    """Membuat tabel sesuai schema.sql, migrasi jika perlu, dan mengisi 16 kantin UI."""
    db_path = app.config["DATABASE_PATH"]
    # os.makedirs(os.path.dirname(db_path), exist_ok=True)
    if os.environ.get("VERCEL"):
        db_path = "/tmp/pringku.db"
    else:
        db_path = os.path.join(app.instance_path, "pringku.db")

    schema_path = Path(app.root_path).parent / "schema.sql"
    if not schema_path.exists():
        schema_path = Path(app.root_path) / "schema.sql"

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    _migrate_users_table_if_needed(conn)

    with open(schema_path, "r", encoding="utf-8") as f:
        conn.executescript(f.read())

    # Pastikan 16 lokasi kantin referensi (PRD §4.1) selalu tersedia
    for canteen_name, location_label, description in app.config["REFERENCE_CANTEENS"]:
        conn.execute(
            """
            INSERT OR IGNORE INTO kantins (canteen_name, location_label, description)
            VALUES (?, ?, ?)
            """,
            (canteen_name, location_label, description),
        )
    conn.commit()
    conn.close()
