/**
 * Utilitas umum JavaScript PringKu.
 * Disediakan pada namespace global window.PringKuUtils agar mudah dipanggil & dimodifikasi.
 */
(function () {
  "use strict";

  function formatRupiah(amount) {
    const num = Math.round(Number(amount) || 0);
    return "Rp " + num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  }

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text == null ? "" : String(text);
    return div.innerHTML;
  }

  let toastTimer = null;
  function showToast(message, isError = false) {
    const toast = document.getElementById("globalToast");
    if (!toast) return;
    toast.textContent = message;
    toast.classList.toggle("is-error", Boolean(isError));
    toast.classList.add("is-visible");
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast.classList.remove("is-visible");
    }, 3200);
  }

  async function fetchJson(url, options = {}) {
    const isFormData = options.body instanceof FormData;
    const headers = Object.assign(
      { Accept: "application/json" },
      isFormData ? {} : { "Content-Type": "application/json" },
      options.headers || {}
    );
    const response = await fetch(url, Object.assign({}, options, { headers }));
    let data = {};
    try {
      data = await response.json();
    } catch (_) {
      data = {};
    }
    if (!response.ok) {
      const errMsg = data.error || "Terjadi kesalahan. Silakan coba lagi.";
      throw new Error(errMsg);
    }
    return data;
  }

  function updateCartBadges(count) {
    const qty = Number(count) || 0;
    document.querySelectorAll("[data-cart-badge]").forEach((badge) => {
      badge.textContent = qty;
      badge.style.display = qty > 0 ? "inline-flex" : "none";
    });
  }

  function updateGlobalImpact(impact) {
    if (!impact) return;
    document.querySelectorAll("[data-impact-portions]").forEach((el) => {
      el.textContent = impact.portions_formatted;
    });
    document.querySelectorAll("[data-impact-co2]").forEach((el) => {
      el.textContent = impact.co2_formatted;
    });
  }

  /**
   * Menghasilkan SVG kode QR ilustrasi acak 21x21 (bukan QRIS sungguhan).
   * Sesuai PRD FR-20 & §6.6.5: warna modul #33281A di atas latar putih.
   */
  function generateMockQrSvg() {
    const size = 21;
    const cells = [];

    function isFinderZone(r, c) {
      const topLeft = r < 7 && c < 7;
      const topRight = r < 7 && c >= size - 7;
      const bottomLeft = r >= size - 7 && c < 7;
      return topLeft || topRight || bottomLeft;
    }

    function drawFinder(ox, oy) {
      cells.push(`<rect x="${ox}" y="${oy}" width="7" height="7" fill="#33281A"/>`);
      cells.push(`<rect x="${ox + 1}" y="${oy + 1}" width="5" height="5" fill="#FFFFFF"/>`);
      cells.push(`<rect x="${ox + 2}" y="${oy + 2}" width="3" height="3" fill="#33281A"/>`);
    }

    drawFinder(0, 0);
    drawFinder(size - 7, 0);
    drawFinder(0, size - 7);

    for (let r = 0; r < size; r++) {
      for (let c = 0; c < size; c++) {
        if (isFinderZone(r, c)) continue;
        // Garis pemisah sekitar finder
        if ((r === 7 && (c <= 7 || c >= size - 8)) || (c === 7 && (r <= 7 || r >= size - 8))) {
          continue;
        }
        if (Math.random() > 0.48) {
          cells.push(`<rect x="${c}" y="${r}" width="1" height="1" fill="#33281A"/>`);
        }
      }
    }

    return `<svg viewBox="0 0 ${size} ${size}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Kode QR contoh simulasi">${cells.join("")}</svg>`;
  }

  window.PringKuUtils = {
    formatRupiah,
    escapeHtml,
    showToast,
    fetchJson,
    updateCartBadges,
    updateGlobalImpact,
    generateMockQrSvg,
  };
})();
