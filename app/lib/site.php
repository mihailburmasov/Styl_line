<?php
// data/pages/*.json и шаблоны — один источник содержимого и статический HTML на выходе.
declare(strict_types=1);
function page_data(string $slug): array {
  if (!preg_match('~^[a-z0-9-]+$~', $slug)) throw new InvalidArgumentException('Неверный адрес страницы');
  return read_json(data_path("pages/$slug.json"));
}
function site_structure(): array { return read_json(data_path('structure.json')); }
function render_page(array $page): string {
  $template = APP_DIR . '/templates/' . $page['filename'];
  if (!is_file($template)) throw new RuntimeException('Нет шаблона ' . $page['filename']);
  $html = (string)file_get_contents($template);
  foreach ($page['fields'] as $f) $html = str_replace('{{' . $f['key'] . '}}', (string)$f['value'], $html);
  $company = read_json(data_path('company.json'));
  $safe = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
  $html = str_replace(['+7 (919) 151-69-95', 'tel:+79191516995', 'ООО «ПРОИЗВОДСТВО И ТОЧКА»', '0269048538'], [$safe($company['phone']), $safe($company['phoneHref']), $safe($company['legalName']), $safe($company['inn'])], $html);
  if (preg_match('/\{\{[a-z]\d{3}\}\}/', $html)) throw new RuntimeException('Пустое поле шаблона ' . $page['filename']);
  return $html;
}
function render_site(): array {
  $files = [];
  foreach (site_structure()['pages'] as $slug) {
    $page = page_data($slug);
    if (!empty($page['hidden'])) continue;
    $name = (string)$page['filename'];
    if (!preg_match('~^[a-z0-9-]+\.html$~', $name)) throw new RuntimeException('Недопустимый файл страницы');
    $files[$name] = render_page($page);
  }
  return $files;
}
function build_site(): array {
  return with_lock(function (): array {
    $files = render_site();
    $out = rtrim((string)cfg('out_dir'), '/\\');
    $public = rtrim((string)cfg('public_dir'), '/\\');
    ensure_dir($out);
    if (realpath($public) !== realpath($out)) {
      $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($public, FilesystemIterator::SKIP_DOTS));
      foreach ($it as $item) {
        $rel = str_replace('\\', '/', substr($item->getPathname(), strlen($public) + 1));
        $dest = "$out/$rel"; ensure_dir(dirname($dest));
        if (!is_file($dest) || md5_file($dest) !== md5_file($item->getPathname())) copy($item->getPathname(), $dest);
      }
    }
    $changed = 0;
    foreach ($files as $name => $html) {
      $target = "$out/$name";
      if (is_file($target) && file_get_contents($target) === $html) continue;
      write_file_atomic($target, $html); $changed++;
    }
    $manifest = storage_path('build-manifest.json');
    $previous = is_file($manifest) ? read_json($manifest) : [];
    $removed = 0;
    foreach (array_diff($previous, array_keys($files)) as $name) {
      if (is_file("$out/$name")) { unlink("$out/$name"); $removed++; }
    }
    write_file_atomic($manifest, json_pretty(array_keys($files)));
    return ['pages' => count($files), 'changed' => $changed, 'removed' => $removed];
  });
}
function save_page(array $page): array {
  return with_lock(function () use ($page): array {
    $slug = substr($page['filename'], 0, -5);
    $file = data_path("pages/$slug.json");
    $before = is_file($file) ? file_get_contents($file) : null;
    try {
      write_data_json("pages/$slug.json", $page, 'admin');
      return build_site();
    } catch (Throwable $e) {
      if ($before === null) @unlink($file); else write_file_atomic($file, $before);
      try { build_site(); } catch (Throwable) {}
      throw $e;
    }
  });
}
