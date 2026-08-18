<?php
$resource = $_GET['resource'] ?? '';   // e.g. 'users', 'roles'
$op       = $_GET['op'] ?? '';         // e.g. 'create', 'read', 'update', 'delete'
$lang     = $_GET['lang'] ?? '';

$file = __DIR__ . "/{$lang}/crud/{$resource}_{$op}.php";

if (file_exists($file)) {
    require $file;
} else {
    http_response_code(400);
    echo "Unknown operation: $lang/$resource/$op";
}