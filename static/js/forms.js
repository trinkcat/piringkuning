/**
 * Pratinjau foto & validasi formulir sisi klien untuk:
 * - Ubah Profil (FR-06, §17.7)
 * - Tambah Makanan Mitra (FR-34)
 */
(function () {
  "use strict";

  const { showToast } = window.PringKuUtils;

  function validatePhoneClient(raw) {
    const val = (raw || "").trim();
    if (!val) return "Nomor telepon wajib diisi.";
    if (!/^\+?[0-9\s\-]+$/.test(val)) {
      return "Nomor telepon hanya boleh berisi angka, spasi, tanda hubung, atau awalan +.";
    }
    const digits = val.replace(/\D/g, "");
    if (digits.length < 8 || digits.length > 15) {
      return "Nomor telepon harus terdiri dari 8 sampai 15 digit.";
    }
    return "";
  }

  // --------------------------------------------------------------------------
  // Form Ubah Profil (FR-06)
  // --------------------------------------------------------------------------
  function initProfileForm() {
    const form = document.getElementById("profileForm");
    if (!form) return;

    const fileInput = document.getElementById("profileImageInput");
    const uploadBtn = document.getElementById("uploadProfilePhotoBtn");
    const deleteBtn = document.getElementById("deleteProfilePhotoBtn");
    const removeFlag = document.getElementById("removeProfilePhotoInput");
    const preview = document.getElementById("profilePreviewAvatar");
    const nameInput = document.getElementById("profileName");
    const phoneInput = document.getElementById("profilePhone");

    uploadBtn.addEventListener("click", () => fileInput.click());

    fileInput.addEventListener("change", () => {
      const file = fileInput.files && fileInput.files[0];
      if (!file) return;
      if (!["image/jpeg", "image/png"].includes(file.type)) {
        showToast("Format foto harus JPG atau PNG.", true);
        fileInput.value = "";
        return;
      }
      const reader = new FileReader();
      reader.onload = (ev) => {
        preview.innerHTML = `<img src="${ev.target.result}" alt="Pratinjau foto profil">`;
        removeFlag.value = "0";
        deleteBtn.disabled = false;
        uploadBtn.textContent = "Ubah Foto";
      };
      reader.readAsDataURL(file);
    });

    deleteBtn.addEventListener("click", () => {
      fileInput.value = "";
      removeFlag.value = "1";
      const initials = (nameInput.value.trim()[0] || preview.dataset.initials || "P").toUpperCase();
      preview.textContent = initials;
      deleteBtn.disabled = true;
      uploadBtn.textContent = "Unggah Foto";
    });

    form.addEventListener("submit", (e) => {
      let valid = true;
      const nameErr = document.getElementById("profileNameError");
      const phoneErr = document.getElementById("profilePhoneError");

      if (!nameInput.value.trim()) {
        nameInput.classList.add("is-invalid");
        nameErr.textContent = "Nama lengkap wajib diisi.";
        valid = false;
      } else {
        nameInput.classList.remove("is-invalid");
        nameErr.textContent = "";
      }

      const phoneMsg = validatePhoneClient(phoneInput.value);
      if (phoneMsg) {
        phoneInput.classList.add("is-invalid");
        phoneErr.textContent = phoneMsg;
        valid = false;
      } else {
        phoneInput.classList.remove("is-invalid");
        phoneErr.textContent = "";
      }

      if (!valid) {
        e.preventDefault();
        showToast("Periksa kembali kolom yang masih belum valid.", true);
      }
    });
  }

  // --------------------------------------------------------------------------
  // Form Tambah Makanan Mitra (FR-34)
  // --------------------------------------------------------------------------
  function initAddFoodForm() {
    const form = document.getElementById("addFoodForm");
    if (!form) return;

    const fileInput = document.getElementById("foodImageInput");
    const dropzone = document.getElementById("foodDropzone");
    const uploadBtn = document.getElementById("uploadFoodPhotoBtn");
    const deleteBtn = document.getElementById("deleteFoodPhotoBtn");
    const defaultDropzoneHtml = dropzone.innerHTML;

    const triggerUpload = () => fileInput.click();
    uploadBtn.addEventListener("click", triggerUpload);
    dropzone.addEventListener("click", triggerUpload);
    dropzone.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        triggerUpload();
      }
    });

    fileInput.addEventListener("change", () => {
      const file = fileInput.files && fileInput.files[0];
      if (!file) return;
      if (!["image/jpeg", "image/png"].includes(file.type)) {
        showToast("Format foto harus JPG atau PNG.", true);
        fileInput.value = "";
        return;
      }
      const reader = new FileReader();
      reader.onload = (ev) => {
        dropzone.innerHTML = `<img src="${ev.target.result}" alt="Pratinjau foto makanan">`;
        dropzone.classList.add("has-image");
        deleteBtn.disabled = false;
        uploadBtn.textContent = "Ubah Foto";
      };
      reader.readAsDataURL(file);
    });

    deleteBtn.addEventListener("click", () => {
      fileInput.value = "";
      dropzone.innerHTML = defaultDropzoneHtml;
      dropzone.classList.remove("has-image");
      deleteBtn.disabled = true;
      uploadBtn.textContent = "Unggah Foto";
    });

    form.addEventListener("submit", (e) => {
      let valid = true;
      const nameInput = document.getElementById("addFoodName");
      const stockInput = document.getElementById("addFoodStock");
      const priceInput = document.getElementById("addFoodPrice");

      const nameErr = document.getElementById("addFoodNameError");
      const stockErr = document.getElementById("addFoodStockError");
      const priceErr = document.getElementById("addFoodPriceError");

      if (!nameInput.value.trim()) {
        nameInput.classList.add("is-invalid");
        nameErr.textContent = "Nama makanan wajib diisi.";
        valid = false;
      } else {
        nameInput.classList.remove("is-invalid");
        nameErr.textContent = "";
      }

      const stockVal = Number(stockInput.value);
      if (stockInput.value === "" || !Number.isInteger(stockVal) || stockVal < 0) {
        stockInput.classList.add("is-invalid");
        stockErr.textContent = "Jumlah porsi harus bilangan bulat tidak negatif (0 atau lebih).";
        valid = false;
      } else {
        stockInput.classList.remove("is-invalid");
        stockErr.textContent = "";
      }

      const priceVal = Number(priceInput.value);
      if (priceInput.value === "" || !Number.isInteger(priceVal) || priceVal <= 0) {
        priceInput.classList.add("is-invalid");
        priceErr.textContent = "Harga harus bilangan bulat positif (lebih dari 0).";
        valid = false;
      } else {
        priceInput.classList.remove("is-invalid");
        priceErr.textContent = "";
      }

      if (!valid) {
        e.preventDefault();
        showToast("Periksa kembali kolom formulir makanan.", true);
      }
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    initProfileForm();
    initAddFoodForm();
  });
})();
