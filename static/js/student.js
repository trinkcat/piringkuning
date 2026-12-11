/**
 * Interaksi sisi Mahasiswa:
 * - Tambah cepat ke keranjang dari kartu makanan (FR-18)
 * - Karusel Rekomendasi Hari Ini (FR-28)
 * - Pengelolaan keranjang & proses Checkout (FR-17, FR-19, FR-20)
 */
(function () {
  "use strict";

  const { escapeHtml, showToast, fetchJson, updateCartBadges } = window.PringKuUtils;

  async function quickAddToCart(foodId) {
    try {
      const res = await fetchJson("/api/cart/add", {
        method: "POST",
        body: JSON.stringify({ food_id: foodId, quantity: 1 }),
      });
      updateCartBadges(res.cart.total_portions);
      showToast(res.message || "Berhasil ditambahkan ke keranjang.");
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function changeCartQty(foodId, newQty) {
    try {
      const res = await fetchJson("/api/cart/update", {
        method: "POST",
        body: JSON.stringify({ food_id: foodId, quantity: newQty }),
      });
      updateCartBadges(res.cart.total_portions);
      window.location.reload();
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function removeCartItem(foodId) {
    try {
      const res = await fetchJson("/api/cart/remove", {
        method: "POST",
        body: JSON.stringify({ food_id: foodId }),
      });
      updateCartBadges(res.cart.total_portions);
      showToast(res.message || "Item dihapus.");
      window.location.reload();
    } catch (err) {
      showToast(err.message, true);
    }
  }

  // Karusel Rekomendasi Hari Ini (FR-28)
  function initTodayCarousel() {
    const root = document.getElementById("todayCarousel");
    if (!root) return;

    let items = [];
    try {
      items = JSON.parse(root.dataset.items || "[]");
    } catch (_) {
      items = [];
    }
    if (!items.length) return;

    let idx = 0;
    const slideEl = document.getElementById("carouselSlide");
    const photoEl = document.getElementById("carouselPhoto");
    const nameEl = document.getElementById("carouselName");
    const priceEl = document.getElementById("carouselPrice");
    const canteenEl = document.getElementById("carouselCanteen");
    const prevBtn = document.getElementById("carouselPrevBtn");
    const nextBtn = document.getElementById("carouselNextBtn");

    function renderSlide() {
      const item = items[idx];
      if (!item) return;
      slideEl.dataset.foodId = item.food_id;
      nameEl.textContent = item.food_name;
      priceEl.textContent = item.price_formatted;
      canteenEl.textContent = item.location_label;
      if (item.image_path) {
        photoEl.innerHTML = `<img src="/static/${escapeHtml(item.image_path)}" alt="${escapeHtml(item.food_name)}">`;
      } else {
        photoEl.innerHTML = `<svg class="food-placeholder-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 3v7a3 3 0 0 0 6 0V3"/><path d="M7 3v18"/><path d="M16 3v18"/><path d="M16 3c2.5 0 4 2.2 4 5.5 0 2.5-1.2 4.5-4 4.5"/></svg>`;
      }
    }

    if (prevBtn) {
      prevBtn.addEventListener("click", () => {
        idx = (idx - 1 + items.length) % items.length;
        renderSlide();
      });
    }

    if (nextBtn) {
      nextBtn.addEventListener("click", () => {
        idx = (idx + 1) % items.length;
        renderSlide();
      });
    }

    if (slideEl) {
      slideEl.addEventListener("click", () => {
        const fid = Number(slideEl.dataset.foodId);
        if (fid) window.PringKuModals.openFoodModal(fid);
      });
      slideEl.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          const fid = Number(slideEl.dataset.foodId);
          if (fid) window.PringKuModals.openFoodModal(fid);
        }
      });
    }
  }

  // Halaman Keranjang & Checkout (FR-17, FR-19, FR-20)
  function initCartPage() {
    const cartRoot = document.getElementById("cartPageRoot");
    if (!cartRoot) return;

    let selectedPayment = "";

    document.querySelectorAll("#cartPaymentOptions .payment-option").forEach((btn) => {
      btn.addEventListener("click", () => {
        selectedPayment = btn.dataset.method;
        document.querySelectorAll("#cartPaymentOptions .payment-option").forEach((b) => {
          b.classList.toggle("is-selected", b === btn);
          b.classList.remove("is-error");
        });
        document.getElementById("cartPaymentError").style.display = "none";
      });
    });

    const clearBtn = document.getElementById("clearCartBtn");
    if (clearBtn) {
      clearBtn.addEventListener("click", async () => {
        if (!window.confirm("Kosongkan seluruh isi keranjang?")) return;
        try {
          await fetchJson("/api/cart/clear", { method: "POST" });
          updateCartBadges(0);
          window.location.reload();
        } catch (err) {
          showToast(err.message, true);
        }
      });
    }

    const checkoutBtn = document.getElementById("checkoutBtn");
    if (checkoutBtn) {
      checkoutBtn.addEventListener("click", async () => {
        if (!selectedPayment) {
          document.querySelectorAll("#cartPaymentOptions .payment-option").forEach((b) => b.classList.add("is-error"));
          document.getElementById("cartPaymentError").style.display = "block";
          showToast("Pilih metode pembayaran terlebih dahulu.", true);
          return;
        }

        const pickupSlot = document.getElementById("cartPickupSlot").value;
        const totalRaw = Number(document.getElementById("cartTotalDisplay").dataset.totalRaw || 0);

        const performCheckout = async () => {
          const res = await fetchJson("/api/checkout", {
            method: "POST",
            body: JSON.stringify({
              mode: "cart",
              pickup_slot: pickupSlot,
              payment_method: selectedPayment,
            }),
          });
          updateCartBadges(0);
          showToast(res.message);
          setTimeout(() => {
            window.location.href = "/mahasiswa/pesanan";
          }, 600);
        };

        if (selectedPayment === "QRIS") {
          window.PringKuModals.openQrisModal({
            totalAmount: totalRaw,
            onComplete: performCheckout,
          });
        } else {
          checkoutBtn.disabled = true;
          try {
            await performCheckout();
          } catch (err) {
            showToast(err.message, true);
          } finally {
            checkoutBtn.disabled = false;
          }
        }
      });
    }
  }

  // Aksesibilitas papan ketik untuk kartu makanan
  function initFoodCardKeyboard() {
    document.querySelectorAll(".food-card[role='button']").forEach((card) => {
      card.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          const fid = Number(card.dataset.foodId);
          if (fid) window.PringKuModals.openFoodModal(fid);
        }
      });
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initTodayCarousel();
    initCartPage();
    initFoodCardKeyboard();
  });

  window.PringKuStudent = {
    quickAddToCart,
    changeCartQty,
    removeCartItem,
  };
})();
