"""
Fungsi bantu umum: format mata uang, status stok, validasi input, dan unggah foto aman.
"""

import os
import re
import uuid
from io import BytesIO
from flask import current_app
from PIL import Image, UnidentifiedImageError

# Pola nomor telepon: boleh diawali '+', boleh dipisah spasi/tanda hubung, total 8-15 digit (FR-06)
PHONE_ALLOWED_CHARS_RE = re.compile(r"^\+?[0-9\s\-]+$")


def format_rupiah(amount):
    """Memformat angka bulat menjadi format mata uang Indonesia: 'Rp 15.000'."""
    try:
        value = int(amount or 0)
    except (TypeError, ValueError):
        value = 0
    return f"Rp {value:,}".replace(",", ".")


def format_rupiah_compact(amount):
    """Format ringkas untuk kartu dasbor jika angka sangat besar, atau tetap Rp X.XXX."""
    value = int(amount or 0)
    if value >= 1_000_000:
        return format_rupiah(value)
    return format_rupiah(value)


def get_stock_status(stock):
    """
    Menghitung status ketersediaan dari jumlah stok (PRD §6.2 & §11.3):
    - 0       -> Habis
    - 1..5    -> Stok Terbatas
    - > 5     -> Tersedia
    """
    qty = int(stock or 0)
    if qty <= 0:
        return {
            "code": "out",
            "label": "Habis",
            "badge_text": "Habis",
            "css_class": "badge-out",
        }
    if qty <= 5:
        return {
            "code": "limited",
            "label": "Stok Terbatas",
            "badge_text": f"Stok Terbatas ({qty} porsi)",
            "css_class": "badge-limited",
        }
    return {
        "code": "available",
        "label": "Tersedia",
        "badge_text": f"Tersedia ({qty} porsi)",
        "css_class": "badge-available",
    }


def validate_phone_number(phone):
    """
    Memvalidasi nomor telepon sesuai FR-06:
    Wajib diisi, hanya angka dengan opsional awalan '+' dan pemisah spasi/tanda hubung,
    total digit 8 sampai 15.
    """
    cleaned = (phone or "").strip()
    if not cleaned:
        return False, "Nomor telepon wajib diisi."
    if not PHONE_ALLOWED_CHARS_RE.match(cleaned):
        return False, "Nomor telepon hanya boleh berisi angka, spasi, tanda hubung, atau awalan +."
    digits_only = re.sub(r"\D", "", cleaned)
    if not (8 <= len(digits_only) <= 15):
        return False, "Nomor telepon harus terdiri dari 8 sampai 15 digit."
    return True, cleaned


def get_user_initials(name):
    """Mengambil 1 huruf inisial kapital untuk avatar."""
    text = (name or "P").strip()
    return text[0].upper() if text else "P"


def save_uploaded_image(file_storage, subfolder):
    """
    Memvalidasi dan menyimpan berkas foto secara aman (NFR-07):
    - Memeriksa ekstensi (.jpg, .jpeg, .png)
    - Memverifikasi isi gambar asli dengan Pillow (bukan sekadar nama file)
    - Menyimpan dengan nama acak UUID di static/uploads/<subfolder>/
    Mengembalikan path relatif terhadap folder static/ (mis. 'uploads/foods/abc.jpg').
    """
    if not file_storage or not file_storage.filename:
        return None, None

    filename = file_storage.filename.strip()
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    allowed = current_app.config["ALLOWED_IMAGE_EXTENSIONS"]
    if ext not in allowed:
        return None, "Format foto harus JPG atau PNG."

    raw_bytes = file_storage.read()
    max_size = current_app.config["MAX_CONTENT_LENGTH"]
    if len(raw_bytes) == 0:
        return None, "Berkas foto kosong."
    if len(raw_bytes) > max_size:
        return None, "Ukuran foto maksimal 5 MB."

    try:
        img = Image.open(BytesIO(raw_bytes))
        img.verify()
        # Buka ulang setelah verify() untuk memeriksa format sebenarnya
        img = Image.open(BytesIO(raw_bytes))
        if img.format not in ("JPEG", "PNG"):
            return None, "Berkas bukan gambar JPG atau PNG yang valid."
    except (UnidentifiedImageError, OSError, Exception):
        return None, "Berkas gambar tidak valid atau rusak."

    safe_ext = "png" if img.format == "PNG" else "jpg"
    safe_name = f"{uuid.uuid4().hex}.{safe_ext}"
    target_dir = os.path.join(current_app.config["UPLOAD_FOLDER"], subfolder)
    os.makedirs(target_dir, exist_ok=True)
    full_path = os.path.join(target_dir, safe_name)

    with open(full_path, "wb") as f:
        f.write(raw_bytes)

    return f"uploads/{subfolder}/{safe_name}", None


def delete_uploaded_image(relative_path):
    """Menghapus berkas foto lokal secara aman jika berada di dalam folder uploads/."""
    if not relative_path or not relative_path.startswith("uploads/"):
        return
    base_upload = os.path.abspath(current_app.config["UPLOAD_FOLDER"])
    # relative_path berbentuk 'uploads/<subfold>/<file>'
    sub_part = relative_path[len("uploads/"):]
    candidate = os.path.abspath(os.path.join(base_upload, sub_part))
    if candidate.startswith(base_upload) and os.path.isfile(candidate):
        try:
            os.remove(candidate)
        except OSError:
            pass


def format_co2_estimate(portions, kg_per_portion=0.8):
    """
    Menghitung estimasi pengurangan CO2 dari jumlah porsi Completed (PRD FR-29).
    Mengembalikan string mudah dibaca (kg atau Ton).
    """
    total_kg = float(portions or 0) * float(kg_per_portion)
    if total_kg >= 1000:
        return f"{total_kg / 1000:.2f} Ton"
    if total_kg == 0:
        return "0 kg"
    return f"{total_kg:.1f} kg"


ORDER_STATUS_META = {
    "Waiting": {
        "label": "Menunggu Konfirmasi",
        "short_label": "Menunggu",
        "badge_class": "status-waiting",
        "mitra_hint": "Pesanan baru masuk. Terima untuk mulai diproses.",
        "next_status": "Confirmed",
        "next_label": "Terima Pesanan",
        "prev_status": None,
        "step_index": 0,
    },
    "Confirmed": {
        "label": "Dikonfirmasi",
        "short_label": "Dikonfirmasi",
        "badge_class": "status-confirmed",
        "mitra_hint": "Klik saat kamu mulai menyiapkan makanannya.",
        "next_status": "Preparing",
        "next_label": "Mulai Siapkan",
        "prev_status": "Waiting",
        "step_index": 1,
    },
    "Preparing": {
        "label": "Sedang Disiapkan",
        "short_label": "Disiapkan",
        "badge_class": "status-preparing",
        "mitra_hint": "Klik jika makanan sudah selesai dan siap diambil pembeli.",
        "next_status": "Ready",
        "next_label": "Tandai Siap Diambil",
        "prev_status": "Confirmed",
        "step_index": 2,
    },
    "Ready": {
        "label": "Siap Diambil",
        "short_label": "Siap",
        "badge_class": "status-ready",
        "mitra_hint": "Klik setelah pembeli mengambil makanannya.",
        "next_status": "Completed",
        "next_label": "Selesaikan Pesanan",
        "prev_status": "Preparing",
        "step_index": 3,
    },
    "Completed": {
        "label": "Selesai",
        "short_label": "Selesai",
        "badge_class": "status-completed",
        "mitra_hint": "Pesanan sudah selesai.",
        "next_status": None,
        "next_label": None,
        "prev_status": None,
        "step_index": 4,
    },
    "Cancelled": {
        "label": "Dibatalkan",
        "short_label": "Dibatalkan",
        "badge_class": "status-cancelled",
        "mitra_hint": "Tidak perlu tindakan.",
        "next_status": None,
        "next_label": None,
        "prev_status": None,
        "step_index": -1,
    },
}
