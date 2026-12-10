<?php
// Локальные значения. На хостинге параметры переопределяются в config.local.php.
declare(strict_types=1);
return [
  'site_url' => 'http://127.0.0.1:8080',
  'base_path' => '',
  'data_dir' => ROOT_DIR . '/data',
  'public_dir' => ROOT_DIR . '/public',
  'out_dir' => ROOT_DIR . '/dist',
  'storage_dir' => ROOT_DIR . '/storage',
  'admin_local_no_gate' => false,
];
