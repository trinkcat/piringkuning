-- ============================================================================
-- Skema Basis Data SQLite – PringKu
-- Mengacu pada PRD Bagian 11 (Rancangan Data) & Bagian 14.16 (Keranjang Sesi)
-- ============================================================================

PRAGMA foreign_keys = ON;

-- 11.2 Tabel Kantins (dibuat terlebih dahulu karena dirujuk oleh Users & Foods)
CREATE TABLE IF NOT EXISTS kantins (
    canteen_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    canteen_name   TEXT NOT NULL UNIQUE,
    location_label TEXT NOT NULL UNIQUE,
    description    TEXT DEFAULT ''
);

-- 11.1 Tabel Users
CREATE TABLE IF NOT EXISTS users (
    user_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name             TEXT NOT NULL,
    email            TEXT NOT NULL UNIQUE,
    role             TEXT NOT NULL CHECK (role IN ('Mahasiswa', 'Mitra Kantin', 'Admin')),
    phone_number     TEXT NOT NULL DEFAULT '',
    profile_image    TEXT DEFAULT NULL,
    auth_provider    TEXT NOT NULL CHECK (auth_provider IN ('SSO UI', 'Google', 'Internal')),
    provider_user_id TEXT NOT NULL,
    canteen_id       INTEGER DEFAULT NULL,
    is_active        INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    created_at       DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at       DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (canteen_id) REFERENCES kantins(canteen_id) ON DELETE SET NULL
);

-- 11.3 Tabel Foods
CREATE TABLE IF NOT EXISTS foods (
    food_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    canteen_id  INTEGER NOT NULL,
    created_by  INTEGER NOT NULL,
    food_name   TEXT NOT NULL,
    price       INTEGER NOT NULL CHECK (price > 0),
    stock       INTEGER NOT NULL CHECK (stock >= 0),
    category    TEXT NOT NULL CHECK (category IN ('Makanan', 'Minuman', 'Camilan')),
    image_path  TEXT DEFAULT NULL,
    created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (canteen_id) REFERENCES kantins(canteen_id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Keranjang Belanja tersimpan di DB per pengguna Mahasiswa (PRD Bagian 14.16)
CREATE TABLE IF NOT EXISTS cart_items (
    cart_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id      INTEGER NOT NULL,
    food_id      INTEGER NOT NULL,
    quantity     INTEGER NOT NULL CHECK (quantity > 0),
    updated_at   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (user_id, food_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (food_id) REFERENCES foods(food_id) ON DELETE CASCADE
);

-- 11.4 Tabel Orders
-- Setiap item makanan saat checkout menghasilkan satu baris pesanan tersendiri (PRD FR-19, §11.7).
-- food_name_snapshot dan unit_price menyimpan nilai saat checkout agar riwayat transaksi tetap utuh.
CREATE TABLE IF NOT EXISTS orders (
    order_id           TEXT PRIMARY KEY,
    user_id            INTEGER NOT NULL,
    food_id            INTEGER,
    food_name_snapshot TEXT NOT NULL,
    canteen_id         INTEGER NOT NULL,
    quantity           INTEGER NOT NULL CHECK (quantity > 0),
    unit_price         INTEGER NOT NULL CHECK (unit_price > 0),
    total_price        INTEGER NOT NULL CHECK (total_price > 0),
    pickup_slot        TEXT NOT NULL,
    payment_method     TEXT NOT NULL CHECK (payment_method IN ('QRIS', 'Tunai')),
    paid               INTEGER NOT NULL DEFAULT 0 CHECK (paid IN (0, 1)),
    status             TEXT NOT NULL DEFAULT 'Waiting'
                       CHECK (status IN ('Waiting', 'Confirmed', 'Preparing', 'Ready', 'Completed', 'Cancelled')),
    created_at         DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at         DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (food_id) REFERENCES foods(food_id) ON DELETE SET NULL,
    FOREIGN KEY (canteen_id) REFERENCES kantins(canteen_id) ON DELETE CASCADE
);

-- 11.5 Tabel Notifications
CREATE TABLE IF NOT EXISTS notifications (
    notification_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id           INTEGER NOT NULL,
    order_id          TEXT DEFAULT NULL,
    title             TEXT NOT NULL,
    message           TEXT NOT NULL,
    notification_type TEXT NOT NULL DEFAULT 'info',
    is_read           INTEGER NOT NULL DEFAULT 0 CHECK (is_read IN (0, 1)),
    created_at        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE SET NULL
);

-- Tabel Log Aktivitas Sistem (Dasbor Admin)
CREATE TABLE IF NOT EXISTS activity_logs (
    log_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    actor_id     INTEGER DEFAULT NULL,
    actor_name   TEXT NOT NULL,
    actor_role   TEXT NOT NULL,
    action       TEXT NOT NULL,
    category     TEXT NOT NULL CHECK (category IN ('auth', 'user', 'menu', 'order', 'profile', 'system')),
    target_type  TEXT DEFAULT NULL,
    target_id    TEXT DEFAULT NULL,
    description  TEXT NOT NULL,
    ip_address   TEXT DEFAULT '',
    created_at   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (actor_id) REFERENCES users(user_id) ON DELETE SET NULL
);

-- Indeks untuk menjaga performa pencarian, penyaringan, dan laporan (NFR-01)
CREATE INDEX IF NOT EXISTS idx_users_role_active ON users(role, is_active);
CREATE INDEX IF NOT EXISTS idx_foods_canteen ON foods(canteen_id);
CREATE INDEX IF NOT EXISTS idx_foods_category ON foods(category);
CREATE INDEX IF NOT EXISTS idx_orders_user ON orders(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_canteen_status ON orders(canteen_id, status);
CREATE INDEX IF NOT EXISTS idx_orders_created_at ON orders(created_at);
CREATE INDEX IF NOT EXISTS idx_notifications_user ON notifications(user_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_activity_logs_created ON activity_logs(created_at DESC, log_id DESC);
CREATE INDEX IF NOT EXISTS idx_activity_logs_category ON activity_logs(category);
CREATE INDEX IF NOT EXISTS idx_activity_logs_actor ON activity_logs(actor_id);
