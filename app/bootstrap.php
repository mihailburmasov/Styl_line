<?php
// Общие пути, файловые операции и сборка сайта.
declare(strict_types=1);
mb_internal_encoding('UTF-8');
date_default_timezone_set('Asia/Yekaterinburg');
define('APP_DIR', __DIR__);
define('ROOT_DIR', dirname(__DIR__));
function cfg(?string $key = null): mixed {
  static $config = null;
  if ($config === null) {
    $config = require APP_DIR . '/config.php';
    if (is_file(APP_DIR . '/config.local.php')) $config = array_replace($config, require APP_DIR . '/config.local.php');
    foreach (['SITE_URL' => 'site_url', 'SITE_BASE' => 'base_path', 'OUT_DIR' => 'out_dir', 'STORAGE_DIR' => 'storage_dir'] as $env => $k) {
      $v = getenv($env); if ($v !== false) $config[$k] = $v;
    }
  }
  return $key === null ? $config : ($config[$key] ?? null);
}
final class S { public static string $base = ''; public static string $siteUrl = ''; }
S::$base = rtrim((string)cfg('base_path'), '/');
S::$siteUrl = rtrim((string)cfg('site_url'), '/');
require_once APP_DIR . '/lib/fs.php';
require_once APP_DIR . '/lib/site.php';
