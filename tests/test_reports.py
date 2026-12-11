"""Pengujian Laporan Penjualan Completed-Only & Periode 7/30 Hari (PRD §17.6)."""

from tests.conftest import login_as_mitra


def test_sales_report_only_counts_completed_orders_and_supports_7_and_30_days(client, db_conn):
    _, canteen_id = login_as_mitra(client, db_conn, "masroni@gmail.com")

    rep7 = client.get("/api/mitra/reports?period=7").get_json()
    rep30 = client.get("/api/mitra/reports?period=30").get_json()

    # Periode 30 hari mencakup pesanan 12 & 20 hari lalu yang tidak masuk di 7 hari
    assert rep7["period_days"] == 7
    assert rep30["period_days"] == 30
    assert len(rep7["chart_points"]) == 7
    assert len(rep30["chart_points"]) == 6
    assert rep30["total_sales"] > rep7["total_sales"]
    assert rep30["total_orders"] > rep7["total_orders"]

    # Verifikasi rata-rata pesanan sesuai rumus total_sales / total_orders
    assert rep7["average_order"] == round(rep7["total_sales"] / rep7["total_orders"])
    assert rep30["average_order"] == round(rep30["total_sales"] / rep30["total_orders"])

    # Wawasan AI harus ditandai sebagai contoh (FR-43 & §16.14)
    assert rep7["insights"]["is_example"] is True
    assert "contoh" in rep7["insights"]["badge_label"].lower()

    # Pastikan pesanan Cancelled/Waiting tidak ikut menambah total_sales
    non_completed_row = db_conn.execute(
        """
        SELECT COALESCE(SUM(total_price), 0) AS s
        FROM orders
        WHERE canteen_id = ? AND status = 'Completed'
        """,
        (canteen_id,),
    ).fetchone()
    assert rep30["total_sales"] == non_completed_row["s"]
