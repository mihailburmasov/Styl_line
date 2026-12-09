"""Быстрая проверка ссылок и базовой структуры статических страниц."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.h1 = 0
        self.titles = 0

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        self.h1 += tag == 'h1'
        self.titles += tag == 'title'
        for key in ('href', 'src'):
            if values.get(key):
                self.refs.append(values[key])


root = Path(__file__).parent
errors = []
pages = list(root.glob('*.html'))
for path in pages:
    text = path.read_text(encoding='utf-8')
    parser = PageParser()
    parser.feed(text)
    if parser.h1 != 1:
        errors.append(f'{path.name}: заголовков H1: {parser.h1}')
    if parser.titles != 1:
        errors.append(f'{path.name}: тегов title: {parser.titles}')
    for ref in parser.refs:
        if ref.startswith(('https:', 'http:', 'tel:', 'mailto:', '#', 'data:')):
            continue
        target = root / unquote(ref.split('#')[0].split('?')[0])
        if not target.is_file():
            errors.append(f'{path.name}: отсутствует {ref}')
    if path.name != 'privacy.html' and '+7 (919) 151-69-95' not in text:
        errors.append(f'{path.name}: не найден телефон')
    if path.name in ('mebel-dlya-doma.html', 'mebel-dlya-biznesa.html') and text.count('class="catalog-main"') != 6:
        errors.append(f'{path.name}: ожидалось шесть ссылок с карточек услуг')
    if path.name.startswith(('doma-', 'biznes-')) and text.count('class="gallery-open"') != 4:
        errors.append(f'{path.name}: ожидалось четыре примера')

print(f'Проверено страниц: {len(pages)}')
print('\n'.join(errors) if errors else 'Ссылки, заголовки и телефон: без ошибок')
raise SystemExit(bool(errors))
