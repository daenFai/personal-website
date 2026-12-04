<?php
/* TEMPORARY diagnostic for the contact form. Shows which step fails, never prints passwords.
   DELETE THIS FILE FROM THE SERVER RIGHT AFTER USE. */
header('Content-Type: text/plain; charset=utf-8');
header('Cache-Control: no-store');

$step = function (string $name, bool $ok, string $info = '') {
    echo ($ok ? '[OK]   ' : '[FAIL] ') . $name . ($info !== '' ? '  ->  ' . $info : '') . "\n";
    if (!$ok) { exit; }
};

echo "PHP " . PHP_VERSION . "\n\n";
$step('pdo_mysql extension', extension_loaded('pdo_mysql'));
$step('mbstring extension', extension_loaded('mbstring'));

$file = __DIR__ . '/config.php';
$step('config.php exists in htdocs', is_file($file), is_file($file) ? '' : 'check the name (no .txt at the end) and the folder');

try {
    $config = require $file;
    $step('config.php has valid PHP syntax', true);
} catch (Throwable $e) {
    $step('config.php has valid PHP syntax', false, 'line ' . $e->getLine() . ': ' . $e->getMessage() . '  (curly quotes? missing comma?)');
}
$step('config.php returns an array', is_array($config));

foreach (['db_host', 'db_name', 'db_user', 'db_pass', 'ip_salt'] as $k) {
    $has = isset($config[$k]) && $config[$k] !== '';
    $shown = in_array($k, ['db_pass', 'ip_salt'], true) ? '(hidden, length ' . strlen((string)($config[$k] ?? '')) . ')' : ($config[$k] ?? '');
    $step("key '$k' is set", $has, $shown);
}
$step("db_host is not 'localhost'", strtolower($config['db_host']) !== 'localhost', 'use MySQL Hostname from the panel, e.g. sql123.infinityfree.com');

try {
    $pdo = new PDO(
        sprintf('mysql:host=%s;dbname=%s;charset=utf8mb4', $config['db_host'], $config['db_name']),
        $config['db_user'], $config['db_pass'],
        [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
    );
    $step('connect to MySQL', true);
} catch (PDOException $e) {
    $msg = $e->getMessage();
    $hint = '';
    if (strpos($msg, '1045') !== false) $hint = 'wrong db_user or db_pass (use the hosting account password)';
    elseif (strpos($msg, '1049') !== false) $hint = 'wrong db_name (full name with if0_..._ prefix)';
    elseif (strpos($msg, '2002') !== false || strpos($msg, '2005') !== false) $hint = 'wrong db_host';
    elseif (strpos($msg, '1044') !== false) $hint = 'user has no access to this database name';
    $step('connect to MySQL', false, preg_replace('/\'[^\']*\'@\'[^\']*\'/', "'user'@'host'", $msg) . ($hint ? "  HINT: $hint" : ''));
}

try {
    $n = $pdo->query('SELECT COUNT(*) FROM messages')->fetchColumn();
    $step("table 'messages' exists", true, "$n row(s)");
} catch (PDOException $e) {
    $step("table 'messages' exists", false, 'run docs/schema.sql in phpMyAdmin for THIS database');
}

echo "\nAll checks passed. The form should work now.\nDELETE diag.php FROM THE SERVER.\n";
