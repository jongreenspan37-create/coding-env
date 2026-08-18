<?php
$action = $_GET['action'] ?? '';
$lang   = $_GET['lang'] ?? '';

switch ("$lang:$action") {
    case 'python:create_database':
        echo shell_exec('python3 python/create_database.py 2>&1');
        break;
    case 'python:create_tables':
        echo shell_exec('python3 python/create_tables.py 2>&1');
        break;
    case 'python:delete_database':
        echo shell_exec('python3 python/delete_database.py 2>&1');
        break;
    default:
        http_response_code(400);
        echo "Unknown action: $lang:$action";
}