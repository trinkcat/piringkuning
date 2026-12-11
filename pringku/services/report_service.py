"""
Layanan Statistik Dasbor, Ringkasan Dampak, dan Laporan Penjualan
(PRD FR-29, FR-31 s/d FR-33, FR-41 s/d FR-43, Bagian 6.8).

Prinsip utama:
- Penjualan, total pesanan, rata-rata per pesanan, dan makanan diselamatkan
  dihitung HANYA dari pesanan berstatus Completed di basis data SQLite.
- Wawasan AI diberi label 'contoh' secara eksplisit sesuai PRD FR-43 & §16.14.
"""

from datetime import datetime, timedelta
from flask import current_app
from pringku.db import get_db
from pringku.helpers import format_co2_estimate, format_rupiah

INDONESIAN_DAYS = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


def get_global_impact_summary():
    """
    Menghitung total porsi diselamatkan & estimasi CO2 di seluruh platform
    dari pesanan Completed (untuk kotak 'HEMAT MAKANAN' pada sidebar, PRD FR-29).
    """
    db = get_db()
    row = db.execute(
        "SELECT COALESCE(SUM(quantity), 0) AS total_portions FROM orders WHERE status = 'Completed'"
    ).fetchone()
    portions = int(row["total_portions"]) if row else 0
    kg_factor = current_app.config["CO2_KG_PER_PORTION"]
    return {
        "portions_saved": portions,
        "portions_formatted": f"{portions:,}".replace(",", "."),
        "co2_formatted": format_co2_estimate(portions, kg_factor),
        "co2_formula_note": f"Estimasi ({kg_factor} kg CO₂/porsi selesai)",
    }


def get_student_dashboard_stats(user_id):
    """Ringkasan jumlah makanan tersedia dan jumlah pesanan Mahasiswa (PRD FR-09)."""
    db = get_db()
    avail = db.execute("SELECT COUNT(*) AS cnt FROM foods WHERE stock > 0").fetchone()
    orders = db.execute(
        "SELECT COUNT(*) AS cnt FROM orders WHERE user_id = ? AND status != 'Cancelled'",
        (user_id,),
    ).fetchone()
    active_orders = db.execute(
        "SELECT COUNT(*) AS cnt FROM orders WHERE user_id = ? AND status IN ('Waiting','Confirmed','Preparing','Ready')",
        (user_id,),
    ).fetchone()
    return {
        "available_foods_count": int(avail["cnt"]),
        "total_orders_count": int(orders["cnt"]),
        "active_orders_count": int(active_orders["cnt"]),
    }


def get_mitra_dashboard_stats(canteen_id):
    """
    Statistik 4 kartu pada Dasbor Mitra Kantin (PRD FR-30 s/d FR-33):
    1. Total Makanan Aktif (stock > 0)
    2. Pesanan Baru hari ini (status = 'Waiting' pada hari berjalan)
    3. Total Penjualan Hari Ini (SUM total_price dari Completed hari ini)
    4. Makanan Diselamatkan hari ini (SUM quantity dari Completed hari ini)
    """
    db = get_db()
    today_str = datetime.now().strftime("%Y-%m-%d")

    active_foods = db.execute(
        "SELECT COUNT(*) AS cnt FROM foods WHERE canteen_id = ? AND stock > 0",
        (canteen_id,),
    ).fetchone()["cnt"]

    new_orders_today = db.execute(
        """
        SELECT COUNT(*) AS cnt
        FROM orders
        WHERE canteen_id = ? AND status = 'Waiting' AND date(created_at) = ?
        """,
        (canteen_id, today_str),
    ).fetchone()["cnt"]

    completed_today = db.execute(
        """
        SELECT
            COALESCE(SUM(total_price), 0) AS revenue,
            COALESCE(SUM(quantity), 0) AS portions
        FROM orders
        WHERE canteen_id = ? AND status = 'Completed' AND date(updated_at) = ?
        """,
        (canteen_id, today_str),
    ).fetchone()

    revenue_today = int(completed_today["revenue"])
    portions_today = int(completed_today["portions"])

    return {
        "active_foods": int(active_foods),
        "new_orders_today": int(new_orders_today),
        "sales_today": revenue_today,
        "sales_today_formatted": format_rupiah(revenue_today),
        "portions_saved_today": portions_today,
    }


def get_mitra_sales_report(canteen_id, period_days=7):
    """
    Laporan Penjualan Mitra Kantin (PRD FR-41, FR-42, FR-43, §6.8).
    Hanya menghitung pesanan Completed pada periode terpilih (7 atau 30 hari).
    """
    days = 30 if str(period_days) == "30" else 7
    now = datetime.now()
    today = now.date()
    start_date = today - timedelta(days=days - 1)
    start_str = start_date.strftime("%Y-%m-%d")

    db = get_db()

    # Ringkasan transaksi Completed dalam periode terpilih
    summary = db.execute(
        """
        SELECT
            COALESCE(SUM(total_price), 0) AS total_sales,
            COUNT(*) AS total_orders,
            COALESCE(SUM(quantity), 0) AS portions_saved
        FROM orders
        WHERE canteen_id = ?
          AND status = 'Completed'
          AND date(created_at) >= ?
        """,
        (canteen_id, start_str),
    ).fetchone()

    total_sales = int(summary["total_sales"])
    total_orders = int(summary["total_orders"])
    portions_saved = int(summary["portions_saved"])
    avg_order = int(round(total_sales / total_orders)) if total_orders > 0 else 0

    # Agregasi per tanggal untuk grafik batang
    daily_rows = db.execute(
        """
        SELECT
            date(created_at) AS order_date,
            COALESCE(SUM(total_price), 0) AS daily_sales,
            COUNT(*) AS daily_orders
        FROM orders
        WHERE canteen_id = ?
          AND status = 'Completed'
          AND date(created_at) >= ?
        GROUP BY date(created_at)
        ORDER BY order_date ASC
        """,
        (canteen_id, start_str),
    ).fetchall()
    sales_by_date = {r["order_date"]: int(r["daily_sales"]) for r in daily_rows}

    chart_points = []
    if days == 7:
        for offset in range(7):
            d = start_date + timedelta(days=offset)
            d_str = d.strftime("%Y-%m-%d")
            val = sales_by_date.get(d_str, 0)
            chart_points.append(
                {
                    "label": INDONESIAN_DAYS[d.weekday()],
                    "full_label": d.strftime("%d/%m"),
                    "value": val,
                    "formatted": format_rupiah(val),
                }
            )
    else:
        # Periode 30 hari: agregasi menjadi 6 blok @ 5 hari agar grafik batang mudah dibaca di semua layar
        for bucket in range(6):
            b_start = start_date + timedelta(days=bucket * 5)
            b_end = min(b_start + timedelta(days=4), today)
            bucket_sum = 0
            cur_d = b_start
            while cur_d <= b_end:
                bucket_sum += sales_by_date.get(cur_d.strftime("%Y-%m-%d"), 0)
                cur_d += timedelta(days=1)
            chart_points.append(
                {
                    "label": f"{b_start.strftime('%d/%m')}-{b_end.strftime('%d/%m')}",
                    "full_label": f"{b_start.strftime('%d %b')} - {b_end.strftime('%d %b')}",
                    "value": bucket_sum,
                    "formatted": format_rupiah(bucket_sum),
                }
            )

    max_chart_val = max((p["value"] for p in chart_points), default=0)
    for p in chart_points:
        p["height_pct"] = int(round((p["value"] / max_chart_val) * 100)) if max_chart_val > 0 else 0

    # Wawasan AI (aturan sederhana + label 'contoh' sesuai FR-43 & §16.14)
    top_menu_row = db.execute(
        """
        SELECT food_name_snapshot, SUM(quantity) AS total_qty
        FROM orders
        WHERE canteen_id = ?
          AND status = 'Completed'
          AND date(created_at) >= ?
        GROUP BY food_name_snapshot
        ORDER BY total_qty DESC
        LIMIT 1
        """,
        (canteen_id, start_str),
    ).fetchone()

    if top_menu_row:
        top_menu_name = top_menu_row["food_name_snapshot"]
        top_menu_tip = (
            f"Terjual {top_menu_row['total_qty']} porsi dalam {days} hari terakhir. "
            "Saran contoh: pertimbangkan menambah 3–5 porsi untuk besok."
        )
    else:
        top_menu_name = "Belum ada transaksi selesai"
        top_menu_tip = "Saran contoh: pastikan stok menu terisi agar mahasiswa dapat memesan."

    insights = {
        "is_example": True,
        "badge_label": "Wawasan AI · Contoh",
        "disclaimer": "Ringkasan di bawah menggunakan aturan sederhana/contoh, bukan pemrosesan model AI sungguhan.",
        "top_menu_value": top_menu_name,
        "top_menu_suggestion": top_menu_tip,
        "wait_time_value": "10 menit (contoh)",
        "wait_time_suggestion": "Saran contoh: pertimbangkan promo 10% pada jam 16.00–18.00 untuk menu Camilan agar stok cepat habis.",
    }

    return {
        "period_days": days,
        "period_label": f"{days} Hari Terakhir (Pesanan Selesai)",
        "total_sales": total_sales,
        "total_sales_formatted": format_rupiah(total_sales),
        "total_orders": total_orders,
        "average_order": avg_order,
        "average_order_formatted": format_rupiah(avg_order),
        "portions_saved": portions_saved,
        "chart_points": chart_points,
        "insights": insights,
    }
