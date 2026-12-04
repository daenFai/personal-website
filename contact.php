<?php
/**
 * Contact form handler (FR-10, NFR-05).
 * Accepts POST from the site's contact form, validates input on the server,
 * applies a honeypot and a simple rate limit, stores the message in MySQL
 * with a prepared statement and answers with JSON.
 *
 * Never trust the client: every rule from main.js is checked again here.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

function respond(int $status, array $body): void
{
    http_response_code($status);
    echo json_encode($body, JSON_UNESCAPED_UNICODE);
    exit;
}

/* 1. Method check */
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, ['ok' => false, 'code' => 'method_not_allowed']);
}

/* 2. Same-origin check (basic CSRF mitigation): if the browser sends Origin, it must be our host */
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '') {
    $originHost = strtolower((string)parse_url($origin, PHP_URL_HOST));
    $ourHost = strtolower(explode(':', $_SERVER['HTTP_HOST'] ?? '')[0]);
    if ($originHost !== $ourHost) {
        respond(403, ['ok' => false, 'code' => 'forbidden_origin']);
    }
}

/* 3. Honeypot: bots fill the hidden "website" field. Pretend success, store nothing. */
if (trim((string)($_POST['website'] ?? '')) !== '') {
    respond(200, ['ok' => true]);
}

/* 4. Server-side validation (mirrors main.js) */
$name    = trim((string)($_POST['name'] ?? ''));
$email   = trim((string)($_POST['email'] ?? ''));
$message = trim((string)($_POST['message'] ?? ''));
$lang    = (string)($_POST['lang'] ?? 'en');

$errors = [];
if ($name === '' || mb_strlen($name) > 100) {
    $errors[] = 'name';
}
if ($email === '' || mb_strlen($email) > 254 || filter_var($email, FILTER_VALIDATE_EMAIL) === false) {
    $errors[] = 'email';
}
$len = mb_strlen($message);
if ($len < 10 || $len > 2000) {
    $errors[] = 'message';
}
if (!in_array($lang, ['kk', 'ru', 'en'], true)) {
    $lang = 'en';
}
if ($errors) {
    respond(400, ['ok' => false, 'code' => 'validation', 'fields' => $errors]);
}

/* 5. Configuration (credentials live only on the server, never in Git) */
$configFile = __DIR__ . '/config.php';
if (!is_file($configFile)) {
    error_log('contact.php: config.php is missing');
    respond(500, ['ok' => false, 'code' => 'server_error']);
}
/* D-12 (found on deploy): a syntax error in config.php (e.g. "smart quotes" inserted by
   a text editor) used to kill the script with an empty 500 response. ParseError is
   catchable since PHP 7, so fail gracefully with JSON instead. */
try {
    $config = require $configFile;
} catch (Throwable $e) {
    error_log('contact.php: cannot load config.php: ' . $e->getMessage());
    respond(500, ['ok' => false, 'code' => 'server_error']);
}
if (!is_array($config)) {
    error_log('contact.php: config.php must return an array');
    respond(500, ['ok' => false, 'code' => 'server_error']);
}

try {
    $pdo = new PDO(
        sprintf('mysql:host=%s;dbname=%s;charset=utf8mb4', $config['db_host'], $config['db_name']),
        $config['db_user'],
        $config['db_pass'],
        [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_EMULATE_PREPARES => false,
        ]
    );

    /* 6. Rate limit: max 3 messages per 10 minutes from the same (hashed) IP.
          The raw IP is never stored — only a salted SHA-256 hash (privacy).
          Known limitation (review #3): COUNT-then-INSERT is not atomic, so parallel
          requests can slightly exceed the cap; acceptable for a personal site where the
          goal is to slow spam, not to enforce an exact quota. Documented in docs/03_design.md. */
    $ipHash = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . $config['ip_salt']);
    $stmt = $pdo->prepare(
        'SELECT COUNT(*) FROM messages WHERE ip_hash = ? AND created_at > (NOW() - INTERVAL 10 MINUTE)'
    );
    $stmt->execute([$ipHash]);
    if ((int)$stmt->fetchColumn() >= 3) {
        respond(429, ['ok' => false, 'code' => 'rate_limited']);
    }

    /* 7. Store with a prepared statement (no SQL injection). Output escaping is done when reading. */
    $stmt = $pdo->prepare(
        'INSERT INTO messages (name, email, message, lang, ip_hash) VALUES (?, ?, ?, ?, ?)'
    );
    $stmt->execute([$name, $email, $message, $lang, $ipHash]);
} catch (PDOException $e) {
    /* Log details for the author, show nothing internal to the visitor (graceful failure) */
    error_log('contact.php DB error: ' . $e->getMessage());
    respond(500, ['ok' => false, 'code' => 'server_error']);
}

respond(200, ['ok' => true]);
