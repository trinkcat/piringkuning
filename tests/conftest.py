"""Fixture pengujian otomatis PringKu dengan SQLite & folder upload terisolasi."""

import io
import sqlite3
import pytest
from PIL import Image

from config import TestConfig
from pringku import create_app
from seed_data import seed_demo_data_if_empty


@pytest.fixture()
def app(tmp_path):
    db_file = tmp_path / "test_pringku.db"
    upload_dir = tmp_path / "uploads"

    class LocalTestConfig(TestConfig):
        DATABASE_PATH = str(db_file)
        UPLOAD_FOLDER = str(upload_dir)

    application = create_app(config_class=LocalTestConfig, init_database=True)
    seed_demo_data_if_empty(application)
    return application


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def db_conn(app):
    conn = sqlite3.connect(app.config["DATABASE_PATH"])
    conn.row_factory = sqlite3.Row
    yield conn
    conn.close()


def login_as_student(client, db_conn, email="student@ui.ac.id"):
    user = db_conn.execute("SELECT user_id FROM users WHERE email = ?", (email,)).fetchone()
    resp = client.post("/login/mahasiswa", data={"user_id": user["user_id"]}, follow_redirects=False)
    assert resp.status_code == 302
    return user["user_id"]


def login_as_mitra(client, db_conn, email="masroni@gmail.com"):
    user = db_conn.execute("SELECT user_id, canteen_id FROM users WHERE email = ?", (email,)).fetchone()
    resp = client.post("/login/mitra", data={"user_id": user["user_id"]}, follow_redirects=False)
    assert resp.status_code == 302
    return user["user_id"], user["canteen_id"]


def login_as_admin(client, db_conn, email="admin@pringku.ui.ac.id"):
    user = db_conn.execute("SELECT user_id FROM users WHERE email = ?", (email,)).fetchone()
    resp = client.post("/login/admin", data={"user_id": user["user_id"]}, follow_redirects=False)
    assert resp.status_code == 302
    return user["user_id"]


def make_test_png_bytes():
    buf = io.BytesIO()
    img = Image.new("RGB", (24, 24), color=(245, 166, 35))
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf
