"""Разовый перенос статических страниц в шаблоны и JSON без изменения вывода."""
from pathlib import Path
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'app' / 'templates'
DATA = ROOT / 'data' / 'pages'
PUBLIC = ROOT / 'public'
if any(DATA.glob('*.json')):
    raise RuntimeError('Данные уже перенесены. Повторный запуск перезапишет правки из админки.')
TEMPLATES.mkdir(parents=True, exist_ok=True)
DATA.mkdir(parents=True, exist_ok=True)

for name in ('styles.css', 'pages.css', 'script.js'):
    shutil.copy2(ROOT / name, PUBLIC / name)
shutil.copytree(ROOT / 'assets', PUBLIC / 'assets', dirs_exist_ok=True)
for source in ROOT.glob('projects*.html'):
    shutil.copy2(source, PUBLIC / source.name)

pages = ['index.html', 'mebel-dlya-doma.html', 'mebel-dlya-biznesa.html',
         'o-kompanii.html', 'contacts.html', 'privacy.html', '404.html']
pages += [p.name for p in sorted(ROOT.glob('doma-*.html'))]
pages += [p.name for p in sorted(ROOT.glob('biznes-*.html'))]

for filename in pages:
    html = (ROOT / filename).read_text(encoding='utf-8-sig')
    group = 'home' if filename.startswith('doma-') else 'business' if filename.startswith('biznes-') else 'page'
    fields = []
    counter = 0
    def add(kind, label, value):
        global counter
        counter += 1
        key = f'{kind[0]}{counter:03d}'
        fields.append({'key': key, 'type': kind, 'label': label[:90], 'value': value})
        return '{{' + key + '}}'

    def title_sub(m):
        return '<title>' + add('text', 'Заголовок вкладки', m.group(1)) + '</title>'
    html = re.sub(r'<title>([^<>]*)</title>', title_sub, html, count=1)
    def desc_sub(m):
        return m.group(1) + add('text', 'Описание для поиска', m.group(2)) + m.group(3)
    html = re.sub(r'(<meta name="description" content=")([^"]*)(")', desc_sub, html, count=1)

    main = re.search(r'<main(?:\s[^>]*)?>.*?</main>', html, re.S)
    if not main:
        raise RuntimeError(f'{filename}: нет main')
    body = main.group()

    # Одна замена на каждый путь к изображению сохраняет связанные src и data-image.
    media = sorted(set(re.findall(r'assets/[A-Za-z0-9_.-]+\.(?:jpe?g|png|webp|svg)', body)), key=len, reverse=True)
    for asset in media:
        body = body.replace(asset, add('media', 'Изображение: ' + asset.split('/')[-1], asset))

    def alt_sub(m):
        return 'alt="' + add('text', 'Описание изображения: ' + m.group(1)[:60], m.group(1)) + '"'
    body = re.sub(r'alt="([^"]+)"', alt_sub, body)

    def text_sub(m):
        raw = m.group(1)
        clean = re.sub(r'\s+', ' ', raw).strip()
        if len(clean) < 3 or clean in ('Главная', 'Контакты'):
            return m.group(0)
        label = 'Текст: ' + clean[:68]
        return '>' + add('text' if len(clean) <= 85 else 'textarea', label, raw) + '<'
    body = re.sub(r'>([^<>]+)<', text_sub, body)
    html = html[:main.start()] + body + html[main.end():]

    # Первый запуск нового сборщика обязан восстановить исходные байты.
    restored = html
    for field in fields:
        restored = restored.replace('{{' + field['key'] + '}}', field['value'])
    if restored != (ROOT / filename).read_text(encoding='utf-8-sig'):
        raise RuntimeError(f'{filename}: паритет нарушен')

    original = (ROOT / filename).read_bytes()
    newline = '\r\n' if original.count(b'\r\n') == original.count(b'\n') and b'\n' in original else '\n'
    (TEMPLATES / filename).write_bytes(html.replace('\n', newline).encode('utf-8'))
    payload = {'filename': filename, 'group': group, 'hidden': False,
               'fields': fields}
    (DATA / (filename[:-5] + '.json')).write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

structure = {'pages': [name[:-5] for name in pages], 'servicesOrder':
             [name[:-5] for name in pages if name.startswith(('doma-', 'biznes-'))]}
(ROOT / 'data' / 'structure.json').write_text(json.dumps(structure, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(ROOT / 'data' / 'company.json').write_text(json.dumps({
    'name': 'Производство и точка', 'legalName': 'ООО «ПРОИЗВОДСТВО И ТОЧКА»',
    'phone': '+7 (919) 151-69-95', 'phoneHref': 'tel:+79191516995',
    'email': '', 'inn': '0269048538', 'ogrn': '', 'city': 'Октябрьский',
    'privacyEmailConfirmed': False
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(ROOT / 'data' / 'photos.json').write_text('{}\n', encoding='utf-8')
print(f'Перенесено страниц: {len(pages)}; вывод восстановлен без изменений')
