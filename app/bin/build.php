<?php
// Сборка из JSON и шаблонов.
declare(strict_types=1);
require_once dirname(__DIR__) . '/bootstrap.php';
try {
  $r = build_site();
  echo "Собрано страниц: {$r['pages']}, изменено: {$r['changed']}, удалено: {$r['removed']}\n";
} catch (Throwable $e) {
  fwrite(STDERR, 'Ошибка сборки: ' . $e->getMessage() . "\n"); exit(1);
}
