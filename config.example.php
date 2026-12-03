<?php
/**
 * Copy this file to config.php ON THE SERVER ONLY and fill in the values from
 * InfinityFree → MySQL Databases. config.php is listed in .gitignore and is
 * blocked from web access in .htaccess. Never commit real credentials.
 */
return [
    'db_host' => 'sqlXXX.infinityfree.com',
    'db_name' => 'if0_XXXXXXXX_portfolio',
    'db_user' => 'if0_XXXXXXXX',
    'db_pass' => 'CHANGE_ME',
    // any long random string; used to hash visitor IPs for rate limiting
    'ip_salt' => 'CHANGE_ME_TO_A_LONG_RANDOM_STRING',
];
