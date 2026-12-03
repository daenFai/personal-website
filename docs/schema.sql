-- Contact form storage (run once in InfinityFree phpMyAdmin)
CREATE TABLE IF NOT EXISTS messages (
    id          INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100)  NOT NULL,
    email       VARCHAR(254)  NOT NULL,
    message     TEXT          NOT NULL,
    lang        CHAR(2)       NOT NULL DEFAULT 'en',
    ip_hash     CHAR(64)      NOT NULL,          -- salted SHA-256, raw IP is never stored
    created_at  TIMESTAMP     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_rate (ip_hash, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
