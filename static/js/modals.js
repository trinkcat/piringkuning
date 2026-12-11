/**
 * Pengelola Modal PringKu:
 * - Modal Detail Makanan (FR-16)
 * - Modal Simulasi Pembayaran QRIS 3 Menit (FR-20, §6.6, §17.5)
 * - Modal Detail Pesanan Mahasiswa (FR-23, FR-24, FR-25)
 */
(function () {
  "use strict";

  const { formatRupiah, escapeHtml, showToast, fetchJson, updateCartBadges, updateGlobalImpact, generateMockQrSvg } =
    window.PringKuUtils;

  let activeFood = null;
  let activeFoodQty = 1;
  let activeFoodPayment = "";

  // State QRIS timer
  let qrisInterval = null;
  let qrisSecondsLeft = 180;
  let qrisOnComplete = null;

  function open(modalId) {
    const el = document.getElementById(modalId);
    if (!el) return;
    el.classList.add("is-open");
    document.body.style.overflow = "hidden";
  }

  function close(modalId) {
    const el = document.getElementById(modalId);
    if (!el) return;
    el.classList.remove("is-open");
    if (modalId === "qrisModal") {
      stopQrisTimer();
      qrisOnComplete = null;
    }
    if (!document.querySelector(".modal-backdrop.is-open")) {
      document.body.style.overflow = "";
    }
  }

  // Tutup modal saat klik backdrop atau menekan tombol Escape
  document.addEventListener("click", (e) => {
    if (e.target.classList && e.target.classList.contains("modal-backdrop")) {
      close(e.target.id);
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      document.querySelectorAll(".modal-backdrop.is-open").forEach((m) => close(m.id));
    }
  });

  // ==========================================================================
  // 1. MODAL DETAIL MAKANAN (FR-16)
  // ==========================================================================

  function renderFoodModalQty() {
    if (!activeFood) return;
    document.getElementById("foodModalQty").textContent = activeFoodQty;
    document.getElementById("foodModalTotal").textContent = formatRupiah(activeFood.price * activeFoodQty);
    document.getElementById("foodModalMinus").disabled = activeFoodQty <= 1;
    document.getElementById("foodModalPlus").disabled = activeFoodQty >= activeFood.stock;
  }

  async function openFoodModal(foodId) {
    try {
      const res = await fetchJson(`/api/foods/${foodId}`);
      const food = res.food;
      activeFood = food;
      activeFoodQty = 1;
      activeFoodPayment = "";

      document.getElementById("foodModalTitle").textContent = food.food_name;
      document.getElementById("foodModalCanteen").textContent = `${food.canteen_name} · ${food.category}`;
      document.getElementById("foodModalPrice").textContent = food.price_formatted;

      const photoBox = document.getElementById("foodModalPhoto");
      if (food.image_path) {
        photoBox.innerHTML = `<img src="/static/${escapeHtml(food.image_path)}" alt="${escapeHtml(food.food_name)}">`;
      } else {
        photoBox.innerHTML = `<svg class="food-placeholder-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 3v7a3 3 0 0 0 6 0V3"/><path d="M7 3v18"/><path d="M16 3v18"/><path d="M16 3c2.5 0 4 2.2 4 5.5 0 2.5-1.2 4.5-4 4.5"/></svg>`;
      }

      const badge = document.getElementById("foodModalStockBadge");
      badge.className = `badge badge-stock ${food.stock_status.css_class}`;
      badge.textContent = food.stock_status.badge_text;

      // Reset pilihan metode pembayaran
      document.querySelectorAll("#foodModalPaymentOptions .payment-option").forEach((btn) => {
        btn.classList.remove("is-selected", "is-error");
      });
      document.getElementById("foodModalPaymentError").style.display = "none";

      const isOut = food.stock <= 0;
      document.getElementById("foodModalOrderFields").style.display = isOut ? "none" : "block";
      document.getElementById("foodModalOutMessage").style.display = isOut ? "block" : "none";

      if (!isOut) renderFoodModalQty();
      open("foodDetailModal");
    } catch (err) {
      showToast(err.message, true);
    }
  }

  function initFoodModalEvents() {
    const minusBtn = document.getElementById("foodModalMinus");
    const plusBtn = document.getElementById("foodModalPlus");
    if (!minusBtn || !plusBtn) return;

    minusBtn.addEventListener("click", () => {
      if (activeFood && activeFoodQty > 1) {
        activeFoodQty -= 1;
        renderFoodModalQty();
      }
    });

    plusBtn.addEventListener("click", () => {
      if (activeFood && activeFoodQty < activeFood.stock) {
        activeFoodQty += 1;
        renderFoodModalQty();
      }
    });

    document.querySelectorAll("#foodModalPaymentOptions .payment-option").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeFoodPayment = btn.dataset.method;
        document.querySelectorAll("#foodModalPaymentOptions .payment-option").forEach((b) => {
          b.classList.toggle("is-selected", b === btn);
          b.classList.remove("is-error");
        });
        document.getElementById("foodModalPaymentError").style.display = "none";
      });
    });

    document.getElementById("foodModalAddCartBtn").addEventListener("click", async () => {
      if (!activeFood) return;
      try {
        const res = await fetchJson("/api/cart/add", {
          method: "POST",
          body: JSON.stringify({ food_id: activeFood.food_id, quantity: activeFoodQty }),
        });
        updateCartBadges(res.cart.total_portions);
        close("foodDetailModal");
        showToast(`${activeFood.food_name} (${activeFoodQty}x) masuk ke keranjang.`);
      } catch (err) {
        showToast(err.message, true);
      }
    });

    document.getElementById("foodModalOrderNowBtn").addEventListener("click", async () => {
      if (!activeFood) return;
      if (!activeFoodPayment) {
        document.querySelectorAll("#foodModalPaymentOptions .payment-option").forEach((b) => b.classList.add("is-error"));
        document.getElementById("foodModalPaymentError").style.display = "block";
        return;
      }

      const pickupSlot = document.getElementById("foodModalPickupSlot").value;
      const totalAmount = activeFood.price * activeFoodQty;
      const payload = {
        mode: "direct",
        food_id: activeFood.food_id,
        quantity: activeFoodQty,
        pickup_slot: pickupSlot,
        payment_method: activeFoodPayment,
      };

      const executeOrder = async () => {
        const res = await fetchJson("/api/checkout", {
          method: "POST",
          body: JSON.stringify(payload),
        });
        showToast(res.message);
        setTimeout(() => {
          window.location.href = "/mahasiswa/pesanan";
        }, 600);
      };

      if (activeFoodPayment === "QRIS") {
        close("foodDetailModal");
        openQrisModal({ totalAmount, onComplete: executeOrder });
      } else {
        try {
          await executeOrder();
          close("foodDetailModal");
        } catch (err) {
          showToast(err.message, true);
        }
      }
    });
  }

  // ==========================================================================
  // 2. MODAL SIMULASI PEMBAYARAN QRIS 3 MENIT (FR-20, §6.6, §17.5)
  // ==========================================================================

  function stopQrisTimer() {
    if (qrisInterval) {
      clearInterval(qrisInterval);
      qrisInterval = null;
    }
  }

  function renderQrisTimer() {
    const mins = Math.floor(qrisSecondsLeft / 60);
    const secs = qrisSecondsLeft % 60;
    const text = `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
    const timerEl = document.getElementById("qrisTimerDisplay");
    if (timerEl) {
      timerEl.textContent = text;
      timerEl.classList.toggle("is-urgent", qrisSecondsLeft <= 30);
    }
  }

  function startQrisSession() {
    stopQrisTimer();
    const configured = parseInt(document.body.dataset.qrisTimeout || "180", 10);
    qrisSecondsLeft = Number.isFinite(configured) && configured > 0 ? configured : 180;

    const codeBox = document.getElementById("qrisCodeBox");
    const svgBox = document.getElementById("qrisSvgContainer");
    const activeActions = document.getElementById("qrisActiveActions");
    const expiredActions = document.getElementById("qrisExpiredActions");

    codeBox.classList.remove("is-expired");
    svgBox.innerHTML = generateMockQrSvg();
    activeActions.style.display = "grid";
    expiredActions.style.display = "none";
    renderQrisTimer();

    qrisInterval = setInterval(() => {
      qrisSecondsLeft -= 1;
      if (qrisSecondsLeft <= 0) {
        qrisSecondsLeft = 0;
        renderQrisTimer();
        stopQrisTimer();
        codeBox.classList.add("is-expired");
        activeActions.style.display = "none";
        expiredActions.style.display = "grid";
      } else {
        renderQrisTimer();
      }
    }, 1000);
  }

  function openQrisModal({ totalAmount, onComplete }) {
    qrisOnComplete = onComplete;
    document.getElementById("qrisTotalDisplay").textContent = formatRupiah(totalAmount);
    startQrisSession();
    open("qrisModal");
  }

  function initQrisModalEvents() {
    const cancelBtn = document.getElementById("qrisCancelBtn");
    const cancelExpBtn = document.getElementById("qrisCancelExpiredBtn");
    const regenBtn = document.getElementById("qrisRegenerateBtn");
    const completeBtn = document.getElementById("qrisCompleteBtn");
    if (!cancelBtn) return;

    const handleCancel = () => {
      close("qrisModal");
      showToast("Pembayaran QRIS dibatalkan. Pesanan tidak dibuat.");
    };

    cancelBtn.addEventListener("click", handleCancel);
    cancelExpBtn.addEventListener("click", handleCancel);
    regenBtn.addEventListener("click", () => {
      startQrisSession();
      showToast("Kode QRIS simulasi baru telah dibuat.");
    });

    completeBtn.addEventListener("click", async () => {
      if (qrisSecondsLeft <= 0 || !qrisOnComplete) return;
      completeBtn.disabled = true;
      try {
        const callback = qrisOnComplete;
        stopQrisTimer();
        await callback();
        close("qrisModal");
      } catch (err) {
        showToast(err.message, true);
        startQrisSession();
      } finally {
        completeBtn.disabled = false;
      }
    });
  }

  // ==========================================================================
  // 3. MODAL DETAIL PESANAN MAHASISWA (FR-23, FR-24, FR-25)
  // ==========================================================================

  async function openOrderModal(orderId) {
    try {
      const res = await fetchJson(`/api/orders/${encodeURIComponent(orderId)}`);
      const o = res.order;

      document.getElementById("orderModalTitle").textContent = `${o.food_name_snapshot} (${o.quantity}x)`;
      document.getElementById("orderModalId").textContent = `#${o.order_id}`;
      document.getElementById("orderModalCanteen").textContent = o.location_label;
      document.getElementById("orderModalPickup").textContent = `${o.pickup_slot} WIB`;
      document.getElementById("orderModalPayment").textContent = o.payment_label;
      document.getElementById("orderModalStatus").textContent = o.status_meta.label;
      document.getElementById("orderModalTotal").textContent = o.total_price_formatted;

      const actionsEl = document.getElementById("orderModalActions");
      actionsEl.innerHTML = "";

      if (o.can_student_cancel) {
        actionsEl.className = "modal-actions";
        const cancelBtn = document.createElement("button");
        cancelBtn.type = "button";
        cancelBtn.className = "btn btn-danger";
        cancelBtn.textContent = "Batalkan Pesanan";
        cancelBtn.addEventListener("click", async () => {
          if (!window.confirm(`Batalkan pesanan #${o.order_id}? Stok makanan akan dikembalikan.`)) return;
          try {
            const r = await fetchJson(`/api/orders/${encodeURIComponent(o.order_id)}/cancel`, { method: "POST" });
            close("orderDetailModal");
            showToast(r.message);
            setTimeout(() => window.location.reload(), 500);
          } catch (err) {
            showToast(err.message, true);
          }
        });

        const closeBtn = document.createElement("button");
        closeBtn.type = "button";
        closeBtn.className = "btn btn-secondary";
        closeBtn.textContent = "Tutup";
        closeBtn.addEventListener("click", () => close("orderDetailModal"));

        actionsEl.appendChild(cancelBtn);
        actionsEl.appendChild(closeBtn);
      } else if (o.can_student_confirm_pickup) {
        actionsEl.className = "modal-actions";
        const closeBtn = document.createElement("button");
        closeBtn.type = "button";
        closeBtn.className = "btn btn-secondary";
        closeBtn.textContent = "Tutup";
        closeBtn.addEventListener("click", () => close("orderDetailModal"));

        const confirmBtn = document.createElement("button");
        confirmBtn.type = "button";
        confirmBtn.className = "btn btn-primary";
        confirmBtn.textContent = "Sudah Diambil";
        confirmBtn.addEventListener("click", async () => {
          try {
            const r = await fetchJson(`/api/orders/${encodeURIComponent(o.order_id)}/confirm-pickup`, { method: "POST" });
            updateGlobalImpact(r.impact);
            close("orderDetailModal");
            showToast(r.message);
            setTimeout(() => window.location.reload(), 500);
          } catch (err) {
            showToast(err.message, true);
          }
        });

        actionsEl.appendChild(closeBtn);
        actionsEl.appendChild(confirmBtn);
      } else {
        actionsEl.className = "modal-actions single-col";
        const closeBtn = document.createElement("button");
        closeBtn.type = "button";
        closeBtn.className = "btn btn-secondary";
        closeBtn.textContent = "Tutup";
        closeBtn.addEventListener("click", () => close("orderDetailModal"));
        actionsEl.appendChild(closeBtn);
      }

      open("orderDetailModal");
    } catch (err) {
      showToast(err.message, true);
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    initFoodModalEvents();
    initQrisModalEvents();
  });

  window.PringKuModals = {
    open,
    close,
    openFoodModal,
    openQrisModal,
    openOrderModal,
  };
})();
