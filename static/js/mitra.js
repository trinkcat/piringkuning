/**
 * Interaksi sisi Mitra Kantin:
 * - Pengelolaan status pesanan & konfirmasi pembayaran tunai (FR-37 s/d FR-39)
 * - Manajemen stok cepat, Edit, dan Hapus menu (FR-36)
 * - Pergantian periode grafik Laporan Penjualan 7 Hari / 30 Hari (FR-42)
 */
(function () {
  "use strict";

  const { escapeHtml, showToast, fetchJson, updateGlobalImpact } = window.PringKuUtils;

  async function advanceOrder(orderId, direction = "next") {
    try {
      const res = await fetchJson(`/api/mitra/orders/${encodeURIComponent(orderId)}/status`, {
        method: "POST",
        body: JSON.stringify({ direction }),
      });
      updateGlobalImpact(res.impact);
      showToast(res.message);
      setTimeout(() => window.location.reload(), 450);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function markPaid(orderId) {
    try {
      const res = await fetchJson(`/api/mitra/orders/${encodeURIComponent(orderId)}/mark-paid`, {
        method: "POST",
      });
      showToast(res.message);
      setTimeout(() => window.location.reload(), 450);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function adjustStock(foodId, delta) {
    try {
      const res = await fetchJson(`/api/mitra/foods/${foodId}/stock`, {
        method: "POST",
        body: JSON.stringify({ delta }),
      });
      const food = res.food;
      // Perbarui angka stok & badge ketersediaan langsung di DOM
      document.querySelectorAll(`[data-stock-qty="${foodId}"]`).forEach((el) => {
        el.textContent = food.stock;
      });
      document.querySelectorAll(`[data-stock-badge="${foodId}"]`).forEach((badge) => {
        badge.className = `badge badge-stock ${food.stock_status.css_class}`;
        badge.textContent = food.stock_status.badge_text;
      });
      showToast(res.message);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function openEditMenuModal(foodId) {
    try {
      const res = await fetchJson(`/api/foods/${foodId}`);
      const f = res.food;
      document.getElementById("editFoodId").value = f.food_id;
      document.getElementById("editFoodName").value = f.food_name;
      document.getElementById("editFoodStock").value = f.stock;
      document.getElementById("editFoodPrice").value = f.price;
      document.getElementById("editFoodCategory").value = f.category;
      document.getElementById("editFoodImage").value = "";
      document.getElementById("editRemoveImage").value = "0";
      window.PringKuModals.open("editMenuModal");
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function deleteFood(foodId, foodName) {
    if (!window.confirm(`Hapus "${foodName}" dari katalog kantin? Riwayat pesanan lama tetap tersimpan.`)) {
      return;
    }
    try {
      const res = await fetchJson(`/api/mitra/foods/${foodId}/delete`, { method: "POST" });
      showToast(res.message);
      setTimeout(() => window.location.reload(), 450);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  function initEditMenuForm() {
    const form = document.getElementById("editMenuForm");
    if (!form) return;

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const foodId = document.getElementById("editFoodId").value;
      const formData = new FormData(form);
      try {
        const res = await fetchJson(`/api/mitra/foods/${foodId}/edit`, {
          method: "POST",
          body: formData,
        });
        window.PringKuModals.close("editMenuModal");
        showToast(res.message);
        setTimeout(() => window.location.reload(), 450);
      } catch (err) {
        showToast(err.message, true);
      }
    });
  }

  function initReportPeriodToggle() {
    const select = document.getElementById("reportPeriodSelect");
    if (!select) return;

    select.addEventListener("change", async () => {
      const period = select.value;
      try {
        const report = await fetchJson(`/api/mitra/reports?period=${encodeURIComponent(period)}`);

        document.getElementById("reportTotalSales").textContent = report.total_sales_formatted;
        document.getElementById("reportTotalOrders").textContent = report.total_orders;
        document.getElementById("reportAvgOrder").textContent = report.average_order_formatted;
        document.getElementById("reportPortionsSaved").textContent = `${report.portions_saved} porsi`;
        document.querySelectorAll("[data-report-period-label]").forEach((el) => {
          el.textContent = report.period_label;
        });

        document.getElementById("insightTopMenu").textContent = report.insights.top_menu_value;
        document.getElementById("insightTopTip").textContent = report.insights.top_menu_suggestion;

        const chartEl = document.getElementById("salesBarChart");
        chartEl.innerHTML = report.chart_points
          .map((pt) => {
            const h = pt.height_pct > 0 ? pt.height_pct : 2;
            const valLabel = pt.value > 0 ? pt.formatted : "Rp 0";
            return `
              <div class="bar-col" title="${escapeHtml(pt.full_label)}: ${escapeHtml(pt.formatted)}">
                <span class="bar-value-tag">${escapeHtml(valLabel)}</span>
                <div class="bar-track">
                  <div class="bar-fill" style="height: ${h}%;"></div>
                </div>
                <span class="bar-label">${escapeHtml(pt.label)}</span>
              </div>
            `;
          })
          .join("");
      } catch (err) {
        showToast(err.message, true);
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initEditMenuForm();
    initReportPeriodToggle();
  });

  window.PringKuMitra = {
    advanceOrder,
    markPaid,
    adjustStock,
    openEditMenuModal,
    deleteFood,
  };
})();
