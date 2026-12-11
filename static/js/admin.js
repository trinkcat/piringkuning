/**
 * Interaksi sisi Administrator Sistem PringKu:
 * - Modal Tambah & Edit Pengguna (Mahasiswa / Mitra Kantin)
 * - Aktivasi / Nonaktifkan akun pengguna
 * - Hapus pengguna secara aman
 */
(function () {
  "use strict";

  const { showToast, fetchJson } = window.PringKuUtils;

  function syncCanteenFieldVisibility() {
    const roleEl = document.getElementById("adminUserRole");
    const groupEl = document.getElementById("adminUserCanteenGroup");
    const canteenEl = document.getElementById("adminUserCanteen");
    if (!roleEl || !groupEl || !canteenEl) return;

    const isMitra = roleEl.value === "Mitra Kantin";
    groupEl.style.display = isMitra ? "block" : "none";
    canteenEl.required = isMitra;
    if (!isMitra) {
      canteenEl.value = "";
    }
  }

  function setFormError(message) {
    const errEl = document.getElementById("adminUserFormError");
    if (!errEl) return;
    if (message) {
      errEl.textContent = message;
      errEl.style.display = "block";
    } else {
      errEl.textContent = "";
      errEl.style.display = "none";
    }
  }

  function openCreateUserModal() {
    const form = document.getElementById("adminUserForm");
    if (!form) return;
    form.reset();
    document.getElementById("adminUserId").value = "";
    document.getElementById("adminUserRole").value = "Mahasiswa";
    document.getElementById("adminUserModalTitle").textContent = "Tambah Pengguna Baru";
    document.getElementById("adminUserModalSubtitle").textContent =
      "Tambahkan akun Mahasiswa atau Mitra Kantin baru ke sistem PringKu.";
    document.getElementById("adminUserSubmitBtn").textContent = "Simpan Pengguna";
    setFormError("");
    syncCanteenFieldVisibility();
    window.PringKuModals.open("adminUserModal");
  }

  async function openEditUserModal(userId) {
    try {
      const res = await fetchJson(`/api/admin/users/${userId}`);
      const u = res.user;

      document.getElementById("adminUserId").value = u.user_id;
      document.getElementById("adminUserName").value = u.name || "";
      document.getElementById("adminUserEmail").value = u.email || "";
      document.getElementById("adminUserRole").value = u.role || "Mahasiswa";
      document.getElementById("adminUserPhone").value = u.phone_number || "";
      document.getElementById("adminUserCanteen").value = u.canteen_id ? String(u.canteen_id) : "";

      document.getElementById("adminUserModalTitle").textContent = "Edit Pengguna";
      document.getElementById("adminUserModalSubtitle").textContent = `Perbarui informasi akun ${u.name}.`;
      document.getElementById("adminUserSubmitBtn").textContent = "Simpan Perubahan";
      setFormError("");
      syncCanteenFieldVisibility();
      window.PringKuModals.open("adminUserModal");
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function toggleUserStatus(userId, activate, userName) {
    const actionWord = activate ? "mengaktifkan kembali" : "menonaktifkan";
    if (
      !activate &&
      !window.confirm(
        `Nonaktifkan akun "${userName}"? Pengguna tidak akan bisa masuk ke PringKu sampai diaktifkan kembali.`
      )
    ) {
      return;
    }

    try {
      const res = await fetchJson(`/api/admin/users/${userId}/status`, {
        method: "POST",
        body: JSON.stringify({ is_active: Boolean(activate) }),
      });
      showToast(res.message || `Berhasil ${actionWord} akun.`);
      setTimeout(() => window.location.reload(), 450);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  async function deleteUser(userId, userName) {
    if (
      !window.confirm(
        `Hapus akun "${userName}" secara permanen? Semua data menu/keranjang terkait akun ini akan ikut terhapus.`
      )
    ) {
      return;
    }

    try {
      const res = await fetchJson(`/api/admin/users/${userId}/delete`, {
        method: "POST",
      });
      showToast(res.message);
      setTimeout(() => window.location.reload(), 450);
    } catch (err) {
      showToast(err.message, true);
    }
  }

  function initAdminUserForm() {
    const form = document.getElementById("adminUserForm");
    const roleEl = document.getElementById("adminUserRole");
    if (roleEl) {
      roleEl.addEventListener("change", syncCanteenFieldVisibility);
    }
    if (!form) return;

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      setFormError("");

      const userId = document.getElementById("adminUserId").value.trim();
      const role = document.getElementById("adminUserRole").value;
      const canteenVal = document.getElementById("adminUserCanteen").value;
      const payload = {
        name: document.getElementById("adminUserName").value.trim(),
        email: document.getElementById("adminUserEmail").value.trim(),
        role,
        phone_number: document.getElementById("adminUserPhone").value.trim(),
        canteen_id: role === "Mitra Kantin" && canteenVal ? Number(canteenVal) : null,
      };

      const submitBtn = document.getElementById("adminUserSubmitBtn");
      submitBtn.disabled = true;

      try {
        const url = userId ? `/api/admin/users/${userId}/edit` : "/api/admin/users";
        const res = await fetchJson(url, {
          method: "POST",
          body: JSON.stringify(payload),
        });
        window.PringKuModals.close("adminUserModal");
        showToast(res.message);
        setTimeout(() => window.location.reload(), 450);
      } catch (err) {
        setFormError(err.message);
      } finally {
        submitBtn.disabled = false;
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initAdminUserForm();
  });

  window.PringKuAdmin = {
    openCreateUserModal,
    openEditUserModal,
    toggleUserStatus,
    deleteUser,
  };
})();
