<?php
$table = $_GET['table'] ?? '';   // e.g. 'users', 'roles'
$op       = $_GET['op'] ?? '';         // e.g. 'create', 'read', 'update', 'delete'
$lang     = $_GET['lang'] ?? '';

if ($lang === 'python'){
    $file = __DIR__ ."/python/crud/{$table}_{$op}.py";
    if (file_exists($file)){
        $data = json_decode(file_get_contents('php://input'), true);

        $process = proc_open(
            "python3 " . escapeshellarg($file) . " 2>&1", 
            [0 => ['pipe', 'r'], 1 => ['pipe', 'w']],
            $pipes
        );
        
        if (is_resource($process)) {
            fwrite($pipes[0], json_encode($data));
            fclose($pipes[0]);
            echo stream_get_contents($pipes[1]);
            fclose($pipes[1]);
            proc_close($process);
        } else {
            http_response_code(500);
            echo "Failed to start process";
        }
    } else {
        http_response_code(400);
        echo "Unknown operation: $lang/$table/$op";
    }
}
        
        

if ($lang === 'php') {
    $file = __DIR__ . "/php/crud/{$table}_{$op}.php";
    if (file_exists($file)) {
        require $file;
    } else {
        http_response_code(400);
        echo "Unknown operation: $lang/$table/$op";
    }
}