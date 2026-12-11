"""
Titik masuk utama untuk menjalankan server web PringKu.

Jalankan secara lokal dengan:
    python3 app.py
atau melalui Flask CLI:
    flask --app app run --debug
"""

import os
from pringku import create_app
from seed_data import ensure_demo_admin_and_logs, seed_demo_data_if_empty

app = create_app(init_database=False)

# Saat DEMO_MODE aktif dan database masih kosong (belum ada user),
# isi otomatis dengan data dummy awal agar aplikasi langsung siap diuji.
if app.config.get("DEMO_MODE"):
    seed_demo_data_if_empty(app)
    ensure_demo_admin_and_logs(app)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "true").lower() in ("1", "true", "yes")
    app.run(host="127.0.0.1", port=port, debug=debug)
