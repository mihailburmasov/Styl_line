<?php
declare(strict_types=1);
require_once dirname(__DIR__) . '/bootstrap.php';
require_once __DIR__ . '/auth.php';
header('X-Robots-Tag: noindex, nofollow');
header('X-Frame-Options: DENY');
header('Cache-Control: no-store');
header('Content-Type: text/html; charset=utf-8');
$base = rtrim((string)cfg('base_path'), '/') . '/admin';
$uri = rawurldecode(parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/');
if ($uri !== $base && !str_starts_with($uri, $base . '/')) { http_response_code(404); exit; }
$route = trim(substr($uri, strlen($base)), '/');
$acc = admin_account();
if ($acc && $route !== '' && hash_equals((string)$acc['secret'], $route)) {
  gate_open(); header('Location: ' . $base . '/', true, 303); exit;
}
if (!gate_passed()) { http_response_code(404); readfile(cfg('out_dir') . '/404.html'); exit; }
function esc(mixed $s): string { return htmlspecialchars((string)$s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }
function jump(string $query = ''): never { global $base; header('Location: ' . $base . '/' . $query, true, 303); exit; }
function token(): string { return esc((string)(session_current()['csrf'] ?? '')); }
if ($route === 'login') {
  $error = '';
  if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $error = login_attempt((string)($_POST['password'] ?? '')) ?? '';
    if ($error === '') jump();
  }
  echo '<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Вход</title><style>body{font:17px Arial;background:#f2eee7;padding:8vh 1rem}form{max-width:370px;margin:auto;background:white;padding:2rem;border-radius:12px}input,button{box-sizing:border-box;width:100%;padding:12px;margin:8px 0;font:inherit}button{background:#403a32;color:white;border:0}small{color:#a22}</style><form method="post"><h1>Управление сайтом</h1><label>Пароль<input type="password" name="password" required autofocus></label><button>Войти</button><small>' . esc($error) . '</small></form></html>'; exit;
}
if (!session_current()) jump('login');
if ($route === 'logout') { session_end(); jump('login'); }
$error = '';
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
  $session = session_current();
  if (!$session || !hash_equals((string)$session['csrf'], (string)($_POST['csrf'] ?? ''))) { http_response_code(403); exit('Неверный защитный код'); }
  try {
    $action = (string)($_POST['action'] ?? '');
    $slug = (string)($_POST['slug'] ?? '');
    if ($action === 'save' || $action === 'restore') {
      if (!preg_match('~^[a-z0-9-]{2,70}$~', $slug)) throw new RuntimeException('Неверное имя страницы');
      $page = page_data($slug);
      if ($action === 'save') {
        foreach ($page['fields'] as &$f) {
          $value = (string)(($_POST['field'] ?? [])[$f['key']] ?? '');
          if (strlen($value) > 12000) throw new RuntimeException('Поле слишком длинное');
          if ($f['type'] === 'media') {
            if ($value !== '' && !preg_match('~^assets/[a-zA-Z0-9_./-]+\.(?:webp|png|jpg|jpeg|svg)$~', $value)) throw new RuntimeException('Неверный путь изображения');
          } else $value = esc($value);
          $f['value'] = $value;
        }
        unset($f);
        $page['hidden'] = isset($_POST['hidden']);
        if (!empty($page['created'])) $page['displayName'] = trim((string)($_POST['displayName'] ?? $page['displayName']));
      } else {
        $name = basename((string)($_POST['revision'] ?? ''));
        if (!preg_match('~^\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d_[a-f0-9]{4}_admin\.json$~', $name)) throw new RuntimeException('Неверная версия');
        $page = read_json(storage_path('revisions/pages__' . $slug . '.json/' . $name));
        if (($page['filename'] ?? '') !== $slug . '.html') throw new RuntimeException('Версия другой страницы');
      }
      save_page($page); jump('?page=' . rawurlencode($slug) . '&saved=1');
    }
    if ($action === 'create') {
      $source = (string)($_POST['source'] ?? '');
      $title = trim((string)($_POST['title'] ?? ''));
      if (!in_array($source, site_structure()['servicesOrder'], true)) throw new RuntimeException('Выберите услугу-образец');
      if (!preg_match('~^(doma|biznes)-[a-z0-9-]{3,55}$~', $slug)) throw new RuntimeException('Адрес должен начинаться с doma- или biznes-');
      if ($title === '' || mb_strlen($title) > 90) throw new RuntimeException('Введите название услуги');
      $origin = page_data($source);
      $group = str_starts_with($slug, 'doma-') ? 'home' : 'business';
      if ($origin['group'] !== $group) throw new RuntimeException('Образец должен быть из того же направления');
      $file = data_path('pages/' . $slug . '.json');
      $template = APP_DIR . '/templates/' . $slug . '.html';
      if (is_file($file) || is_file($template)) throw new RuntimeException('Такая страница уже существует');
      $new = $origin; $new['filename'] = $slug . '.html'; $new['created'] = true;
      $new['displayName'] = $title; $new['hidden'] = true;
      with_lock(function () use ($origin, $new, $source, $slug, $file, $template): void {
        $structure = site_structure();
        $old = file_get_contents(data_path('structure.json'));
        try {
          write_file_atomic($template, file_get_contents(APP_DIR . '/templates/' . $source . '.html'));
          write_file_atomic($file, json_pretty($new));
          $structure['pages'][] = $slug; $structure['servicesOrder'][] = $slug;
          write_data_json('structure.json', $structure, 'admin');
          build_site();
        } catch (Throwable $e) {
          write_file_atomic(data_path('structure.json'), $old);
          @unlink($file); @unlink($template);
          build_site(); throw $e;
        }
      });
      jump('?page=' . rawurlencode($slug) . '&created=1');
    }
    if ($action === 'company') {
      $company = read_json(data_path('company.json'));
      foreach (['phone', 'legalName', 'inn'] as $key) {
        $value = trim((string)($_POST[$key] ?? ''));
        if ($value === '' || strlen($value) > 200) throw new RuntimeException('Заполните реквизиты');
        $company[$key] = $value;
      }
      $company['phoneHref'] = 'tel:+' . preg_replace('~\D~', '', $company['phone']);
      with_lock(function () use ($company): void {
        $before = file_get_contents(data_path('company.json'));
        try { write_data_json('company.json', $company, 'admin'); build_site(); }
        catch (Throwable $e) { write_file_atomic(data_path('company.json'), $before); build_site(); throw $e; }
      });
      jump('?settings=1&saved=1');
    }
    if ($action === 'upload') {
      $file = $_FILES['photo'] ?? null;
      if (!$file || $file['error'] !== UPLOAD_ERR_OK || $file['size'] > 12 * 1024 * 1024) throw new RuntimeException('Нужен файл до 12 МБ');
      $mime = (new finfo(FILEINFO_MIME_TYPE))->file($file['tmp_name']);
      if (!in_array($mime, ['image/jpeg','image/png','image/webp'], true)) throw new RuntimeException('Допустимы JPG, PNG и WebP');
      if (!function_exists('imagewebp')) throw new RuntimeException('На сервере нужен PHP GD с WebP');
      $size = getimagesize($file['tmp_name']);
      if (!$size || $size[0] > 8000 || $size[1] > 8000) throw new RuntimeException('Недопустимый размер изображения');
      $image = match ($mime) { 'image/jpeg' => imagecreatefromjpeg($file['tmp_name']), 'image/png' => imagecreatefrompng($file['tmp_name']), default => imagecreatefromwebp($file['tmp_name']) };
      if (!$image) throw new RuntimeException('Не удалось прочитать изображение');
      $name = 'photo-' . date('Ymd-His') . '-' . bin2hex(random_bytes(4)) . '.webp';
      $dir = cfg('public_dir') . '/assets/uploads'; ensure_dir($dir);
      if (!imagewebp($image, $dir . '/' . $name, 82)) throw new RuntimeException('Ошибка сохранения WebP');
      imagedestroy($image); build_site(); jump('?media=1&uploaded=1');
    }
    throw new RuntimeException('Неизвестное действие');
  } catch (Throwable $e) { $error = $e->getMessage(); }
}
$structure = site_structure();
$selected = (string)($_GET['page'] ?? '');
$page = in_array($selected, $structure['pages'], true) ? page_data($selected) : null;
echo '<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Управление сайтом</title><style>body{margin:0;background:#f3f0e9;color:#292722;font:16px Arial,sans-serif}header{background:#302d28;color:white;padding:18px max(24px,4vw);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}header a{color:white}main{max-width:1100px;margin:30px auto;padding:0 20px}nav{display:flex;gap:16px;flex-wrap:wrap}a{color:#79533a}h1{font-size:30px}.card{background:white;border:1px solid #dfd9cc;border-radius:8px;padding:22px;margin:16px 0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}.grid a{display:block;background:white;padding:17px;border:1px solid #ddd6c9;border-radius:7px;text-decoration:none}.grid small{display:block;color:#6b6258;margin-top:8px}label{display:block;font-weight:bold;margin:15px 0 5px}input[type=text],textarea{width:100%;box-sizing:border-box;border:1px solid #bdb5a8;padding:10px;font:inherit;border-radius:4px}textarea{min-height:95px}button{background:#3f392f;color:white;border:0;border-radius:4px;padding:11px 20px;font:inherit;cursor:pointer}.muted{color:#6b6258}.error{background:#ffe7e3;padding:12px}.ok{background:#e1f1e3;padding:12px}.field{padding:12px 0;border-bottom:1px solid #ece7df}.media img{width:100%;height:150px;object-fit:cover}</style>';
echo '<header><strong>Производство и точка · управление</strong><nav><a href="' . esc($base) . '/">Страницы</a><a href="' . esc($base) . '/?media=1">Медиатека</a><a href="' . esc($base) . '/?settings=1">Реквизиты</a><a href="' . esc((string)cfg('site_url')) . '" target="_blank" rel="noopener">Сайт ↗</a><a href="' . esc($base) . '/logout">Выход</a></nav></header><main>';
if ($error) echo '<p class="error">' . esc($error) . '</p>';
if (isset($_GET['saved'])) echo '<p class="ok">Сохранено. Сайт пересобран.</p>';
if (isset($_GET['uploaded'])) echo '<p class="ok">Фотография загружена.</p>';
if (isset($_GET['created'])) echo '<p class="ok">Страница создана и пока скрыта. Замените тексты и фотографии, затем снимите галочку «Скрыть страницу».</p>';
if ($page) {
  echo '<p><a href="' . esc($base) . '/">← Все страницы</a></p><h1>' . esc($selected) . '</h1><form method="post" class="card"><input type="hidden" name="csrf" value="' . token() . '"><input type="hidden" name="action" value="save"><input type="hidden" name="slug" value="' . esc($selected) . '">';
  if (!empty($page['created'])) echo '<label>Название в каталоге<input type="text" name="displayName" value="' . esc($page['displayName']) . '" required></label>';
  foreach ($page['fields'] as $f) {
    $key = esc($f['key']); $val = html_entity_decode((string)$f['value'], ENT_QUOTES | ENT_HTML5, 'UTF-8');
    echo '<div class="field"><label for="f-' . $key . '">' . esc($f['label']) . '</label>';
    if ($f['type'] === 'textarea') echo '<textarea id="f-' . $key . '" name="field[' . $key . ']">' . esc($val) . '</textarea>';
    else echo '<input id="f-' . $key . '" type="text" name="field[' . $key . ']" value="' . esc($val) . '">';
    if ($f['type'] === 'media') echo '<small>Путь из медиатеки: assets/uploads/photo.webp</small>';
    echo '</div>';
  }
  echo '<label><input type="checkbox" name="hidden"' . (!empty($page['hidden']) ? ' checked' : '') . '> Скрыть страницу</label><p><button>Сохранить и обновить сайт</button></p></form>';
  $versions = glob(storage_path('revisions/pages__' . $selected . '.json/*.json')) ?: []; rsort($versions);
  if ($versions) { echo '<details class="card"><summary>История изменений (' . count($versions) . ')</summary>'; foreach (array_slice($versions, 0, 30) as $v) echo '<form method="post"><input type="hidden" name="csrf" value="' . token() . '"><input type="hidden" name="action" value="restore"><input type="hidden" name="slug" value="' . esc($selected) . '"><input type="hidden" name="revision" value="' . esc(basename($v)) . '"><button>Вернуть ' . esc(basename($v)) . '</button></form>'; echo '</details>'; }
} elseif (isset($_GET['settings'])) {
  $company = read_json(data_path('company.json'));
  echo '<h1>Реквизиты и контакты</h1><form method="post" class="card"><input type="hidden" name="csrf" value="' . token() . '"><input type="hidden" name="action" value="company">';
  foreach (['phone' => 'Телефон', 'legalName' => 'Юридическое название', 'inn' => 'ИНН'] as $key => $label) echo '<label>' . $label . '<input type="text" name="' . $key . '" value="' . esc($company[$key]) . '" required></label>';
  echo '<button>Сохранить</button></form>';
} elseif (isset($_GET['media'])) {
  echo '<h1>Медиатека</h1><form class="card" method="post" enctype="multipart/form-data"><input type="hidden" name="csrf" value="' . token() . '"><input type="hidden" name="action" value="upload"><label>Добавить фотографию<input type="file" name="photo" accept="image/jpeg,image/png,image/webp" required></label><p class="muted">JPG, PNG или WebP до 12 МБ. Сохраняется WebP.</p><button>Загрузить</button></form><div class="grid media">';
  foreach (array_reverse(glob(cfg('public_dir') . '/assets/uploads/*.webp') ?: []) as $f) { $rel = 'assets/uploads/' . basename($f); echo '<div class="card"><img src="' . esc(rtrim((string)cfg('site_url'), '/') . '/' . $rel) . '" alt=""><p><code>' . esc($rel) . '</code></p></div>'; }
  echo '</div>';
} else {
  echo '<h1>Страницы сайта</h1><p class="muted">Изменения хранятся в JSON. Предыдущие версии можно вернуть.</p><div class="grid">';
  foreach ($structure['pages'] as $slug) { $p = page_data($slug); echo '<a href="' . esc($base) . '/?page=' . esc($slug) . '"><strong>' . esc($slug) . '</strong><small>' . (!empty($p['hidden']) ? 'Скрыта · ' : '') . esc($p['group']) . ' · ' . count($p['fields']) . ' полей</small></a>'; }
  echo '</div><details class="card"><summary>Добавить услугу по образцу</summary><form method="post"><input type="hidden" name="csrf" value="' . token() . '"><input type="hidden" name="action" value="create"><label>Адрес страницы<input type="text" name="slug" placeholder="doma-novaya-usluga" required></label><label>Название в каталоге<input type="text" name="title" required></label><label>Образец<select name="source">';
  foreach ($structure['servicesOrder'] as $slug) echo '<option value="' . esc($slug) . '">' . esc($slug) . '</option>';
  echo '</select></label><p class="muted">Новая страница сначала скрыта. Заполните её перед публикацией.</p><button>Создать страницу</button></form></details>';
}
echo '</main></html>';
