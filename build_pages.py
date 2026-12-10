"""Генерация внутренних страниц статического демо."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).parent
PHONE = '+7 (919) 151-69-95'
TEL = 'tel:+79191516995'
COMPANY = 'Производство и точка'
LEGAL = 'ООО «ПРОИЗВОДСТВО И ТОЧКА»'
ADDRESS = '452613, Республика Башкортостан, г. Октябрьский, 35-й микрорайон, д. 14, кв. 53'
BRAND = '<img class="brand-mark" src="assets/logo.svg" alt="" width="44" height="44"><span class="brand-name">ПРОИЗВОДСТВО<br><b>И ТОЧКА.</b></span>'


def header(active):
    links = [
        ('index.html', 'Главная', 'home'),
        ('mebel-dlya-doma.html', 'Для дома', 'home-furniture'),
        ('mebel-dlya-biznesa.html', 'Для бизнеса', 'business'),
        ('o-kompanii.html', 'О компании', 'about'),
    ]
    nav = ''.join(f'<a href="{href}"{(" aria-current=" + chr(34) + "page" + chr(34)) if key == active else ""}>{label}</a>' for href, label, key in links)
    return f'''<div class="demo-strip">Демо-версия · Фотографии иллюстративные · Форма пока не отправляет заявки</div>
<header class="header corporate-header" id="top">
  <a class="brand" href="index.html" aria-label="{COMPANY} — главная">{BRAND}</a>
  <nav class="nav" aria-label="Основная навигация">{nav}<a class="mobile-contact" href="contacts.html">Контакты</a></nav>
  <div class="header-contact"><a class="header-phone" href="{TEL}">{PHONE}</a><span>Октябрьский, Башкортостан</span></div>
  <button class="header-cta open-modal" data-topic="Обсудить проект">Обсудить проект <span>↗</span></button>
  <button class="menu-toggle" aria-label="Открыть меню" aria-expanded="false">☰</button>
</header>'''


def footer():
    return f'''<footer class="footer corporate-footer"><div class="wrap footer-top">
  <div><a class="brand footer-brand" href="index.html">{BRAND}</a><p>Мебель для дома и бизнеса<br>по индивидуальному заказу.</p><span>{LEGAL}<br>ИНН 0269048538 · ОГРН 12502000192155</span></div>
  <div><b>Разделы</b><a href="mebel-dlya-doma.html">Мебель для дома</a><a href="mebel-dlya-biznesa.html">Для предприятий</a><a href="o-kompanii.html">О компании</a><a href="contacts.html">Контакты</a></div>
  <div><b>Контакты</b><a class="footer-phone" href="{TEL}">{PHONE}</a><span>г. Октябрьский, Республика Башкортостан</span><a href="contacts.html#requisites">Реквизиты компании →</a><button class="footer-link open-modal" data-topic="Связаться">Обсудить проект ↗</button></div>
</div><div class="wrap footer-bottom"><span>© 2026 {COMPANY} · Демо-версия</span><a href="privacy.html">Политика конфиденциальности</a><a class="studio" href="https://sitomika.ru/?utm_source=client_site&utm_medium=footer&utm_campaign=production-dot-demo" target="_blank" rel="noopener">Разработано в sitomika.ru</a></div></footer>'''


def modal():
    return '''<dialog class="modal" id="lead-modal" aria-labelledby="modal-title"><button class="modal-close" aria-label="Закрыть окно">×</button><div class="modal-inner"><div class="eyebrow"><span></span> ОБСУДИМ ВАШ ПРОЕКТ</div><h2 id="modal-title">Расскажите,<br><em>что задумали.</em></h2><p class="modal-lead">Звонок уже доступен. Отправку формы подключим после получения рабочего адреса почты.</p><form id="lead-form"><input type="hidden" name="topic" id="form-topic"><label>Ваше имя<input name="name" autocomplete="name" placeholder="Как к вам обращаться" required></label><label>Телефон или e-mail<input name="contact" autocomplete="tel" placeholder="Для ответа на заявку" required></label><label>Коротко о задаче<textarea name="message" placeholder="Например: встроенный шкаф в нишу"></textarea></label><label class="consent"><input type="checkbox" required><span>Согласен(на) с <a href="privacy.html" target="_blank">политикой обработки персональных данных</a></span></label><button class="btn btn-dark" type="submit">Отправить заявку <span>↗</span></button><p class="form-status" role="status" aria-live="polite"></p></form><a class="modal-phone" href="tel:+79191516995">Или позвоните: +7 (919) 151-69-95</a></div></dialog>'''


def page(title, description, active, body):
    return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>{escape(title)} — {COMPANY}</title><meta name="description" content="{escape(description)}"><meta property="og:title" content="{escape(title)} — {COMPANY}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><link rel="icon" type="image/svg+xml" href="assets/logo.svg"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="pages.css"></head><body>{header(active)}<main>{body}</main>{footer()}{modal()}<script src="script.js"></script></body></html>'''


def intro(kicker, title, lead, image, crumb):
    return f'''<section class="page-hero"><div class="page-hero-photo" style="background-image:url('assets/{image}')"></div><div class="page-hero-overlay"></div><div class="wrap page-hero-content"><div class="breadcrumb"><a href="index.html">Главная</a><span>/</span>{crumb}</div><div class="eyebrow light"><span></span>{kicker}</div><h1>{title}</h1><p>{lead}</p><button class="btn btn-light open-modal" data-topic="{crumb}">Обсудить проект <span>↗</span></button></div></section>'''


def section_head(label, title, lead=''):
    return f'<div class="section-label">{label}</div><div class="section-heading"><h2>{title}</h2><p>{lead}</p></div>'


def category(number, title, text, image, alt, href):
    return f'''<article class="catalog-card"><a class="catalog-main" href="{href}" aria-label="Посмотреть примеры: {title}"><img src="assets/{image}" alt="{alt}" loading="lazy"><div class="catalog-card-body"><span>{number}</span><h3>{title}</h3><p>{text}</p><strong class="catalog-view">Посмотреть примеры <span aria-hidden="true">↗</span></strong></div></a><button class="inline-cta open-modal catalog-price" data-topic="{title}">Узнать стоимость <span>↗</span></button></article>'''


def examples(cards):
    content = ''.join(f'''<article class="example-card"><img src="assets/{image}" alt="{alt}" loading="lazy"><div><span class="example-tag">Иллюстрация · не работа компании</span><h3>{title}</h3><p>{text}</p></div></article>''' for title, text, image, alt in cards)
    return f'<div class="example-grid">{content}</div>'


PROJECT_CATEGORIES = [
    ('kuhni', 'Кухни', 'Мебель под планировку и бытовые сценарии.', 'hero.jpg', 'Современная кухня', [
        ('Кухня с островом', 'Центральная рабочая зона и хранение по периметру.', 'hero.jpg'),
        ('Дерево и светлые поверхности', 'Тёплые фасады и открытая композиция.', 'gallery-kitchen-01.jpg'),
        ('Кухня с витринными секциями', 'Сочетание закрытого хранения и лёгких стеклянных акцентов.', 'gallery-kitchen-02.jpg'),
        ('Линейная композиция', 'Рабочая поверхность и встроенная техника вдоль стен.', 'kitchen.jpg'),
    ]),
    ('fasady', 'Кухонные фасады', 'Материалы и цвет задают характер пространства.', 'kitchen.jpg', 'Современные кухонные фасады', [
        ('Светлое дерево', 'Спокойная текстура и ручки в тёплом металле.', 'kitchen.jpg'),
        ('Деревянные фасады', 'Выразительная фактура в сочетании со светлой столешницей.', 'gallery-facade-01.jpg'),
        ('Тёмная палитра', 'Контрастные фасады и лаконичная геометрия.', 'gallery-facade-02.jpg'),
        ('Комбинированное решение', 'Разные материалы для нижних и верхних секций.', 'hero.jpg'),
    ]),
    ('shkafy', 'Шкафы', 'Хранение, встроенное в архитектуру помещения.', 'wardrobe-projects.jpg', 'Современные шкафы в спальне', [
        ('Встроенный шкаф', 'Светлые фасады от пола до потолка.', 'wardrobe-built-in.jpg'),
        ('Гардеробная под скатом', 'Система хранения повторяет линию мансардного потолка.', 'wardrobe-attic.jpg'),
        ('Шкаф со стеклом', 'Остекление и деревянные фасады в одной композиции.', 'wardrobe-gallery.jpg'),
        ('Открытая гардеробная', 'Полки и секции для вещей в отдельном пространстве.', 'wardrobe-niche.jpg'),
    ]),
    ('gostinaya', 'Гостиная', 'Мебель как часть целостного интерьера.', 'living.jpg', 'Интерьер гостиной', [
        ('Зона отдыха', 'Мебель и материалы в спокойной общей палитре.', 'living.jpg'),
        ('Открытые стеллажи', 'Хранение и зонирование без тяжёлых перегородок.', 'gallery-living-01.jpg'),
        ('ТВ-зона', 'Низкие модули и свободное пространство вокруг них.', 'gallery-living-02.jpg'),
        ('Единая композиция', 'Корпусная мебель поддерживает архитектуру комнаты.', 'interior.jpg'),
    ]),
    ('magaziny', 'Магазин', 'Планировка торгового зала и презентация товара.', 'retail.jpg', 'Интерьер магазина', [
        ('Островная выкладка', 'Центральные конструкции и пристенные стеллажи.', 'retail.jpg'),
        ('Торговый зал', 'Открытые витрины и понятная логика движения.', 'store.jpg'),
        ('Магазин с подсветкой', 'Полки и прилавки помогают выделить ассортимент.', 'gallery-shop-01.jpg'),
        ('Ювелирный салон', 'Остеклённые витрины и места для общения с покупателем.', 'gallery-shop-02.jpg'),
    ]),
    ('ofis', 'Офис', 'Мебель для ежедневной работы команды.', 'office.jpg', 'Интерьер офиса', [
        ('Переговорная зона', 'Стол, посадочные места и открытое пространство.', 'office.jpg'),
        ('Зона ожидания', 'Мебель для посетителей и первого контакта.', 'reception.jpg'),
        ('Рабочие места', 'Столы и хранение для повседневных задач.', 'gallery-office-01.jpg'),
        ('Кабинет', 'Компактное рабочее место и мебель для встречи.', 'gallery-office-02.jpg'),
    ]),
]


PHOTO_SETS = {slug: items for slug, title, lead, cover, alt, items in PROJECT_CATEGORIES}

HOME_GALLERIES = [
    ('doma-kuhni.html', 'Кухни на заказ', 'Кухни под планировку и бытовые сценарии.', 'hero.jpg', PHOTO_SETS['kuhni']),
    ('doma-kuhonnye-fasady.html', 'Кухонные фасады', 'Варианты материалов, фактур и сочетаний цвета.', 'kitchen.jpg', PHOTO_SETS['fasady']),
    ('doma-vstroennye-shkafy.html', 'Встроенные шкафы', 'Хранение, встроенное в архитектуру помещения.', 'wardrobe-built-in.jpg', PHOTO_SETS['shkafy']),
    ('doma-garderobnye.html', 'Гардеробные и прихожие', 'Организация хранения для повседневных вещей.', 'wardrobe-niche.jpg', [
        ('Открытая гардеробная', 'Полки и секции для вещей в отдельном пространстве.', 'wardrobe-niche.jpg'),
        ('Шкаф со стеклом', 'Остеклённые секции и деревянные фасады.', 'wardrobe-gallery.jpg'),
        ('Встроенное хранение', 'Шкафы на всю высоту стены.', 'wardrobe-built-in.jpg'),
        ('Светлая композиция', 'Хранение рядом со спальной зоной.', 'wardrobe-home.jpg'),
    ]),
    ('doma-mebel-dlya-komnat.html', 'Мебель для комнат', 'Корпусная мебель для жилых пространств.', 'living.jpg', PHOTO_SETS['gostinaya']),
    ('doma-mansardnye-shkafy.html', 'Мансардные шкафы', 'Мебель для помещений со скатной крышей и сложной геометрией.', 'wardrobe-attic.jpg', [
        ('Гардеробная под скатом', 'Система хранения повторяет линию потолка.', 'wardrobe-attic.jpg'),
        ('Низкие секции', 'Использование пространства там, где высота ограничена.', 'wardrobe-niche.jpg'),
        ('Шкаф на всю высоту', 'Сочетание высоких и низких модулей.', 'wardrobe-built-in.jpg'),
        ('Система хранения', 'Разные секции под размеры помещения.', 'wardrobe-gallery.jpg'),
    ]),
    ('doma-razdvizhnye-sistemy.html', 'Раздвижные системы', 'Шкафы купе и конструкции с раздвижными дверями.', 'wardrobe-gallery.jpg', [
        ('Стеклянные двери', 'Лёгкое остекление и деревянные секции.', 'wardrobe-gallery.jpg'),
        ('Встроенный шкаф', 'Плоскость фасадов вровень с интерьером.', 'wardrobe-built-in.jpg'),
        ('Шкаф в спальне', 'Хранение вдоль стены без лишнего объёма.', 'wardrobe-projects.jpg'),
        ('Светлые фасады', 'Спокойное решение для небольшой комнаты.', 'wardrobe-home.jpg'),
    ]),
]

BUSINESS_GALLERIES = [
    ('biznes-vitriny.html', 'Витрины со стеклом', 'Остеклённые конструкции для презентации товара.', 'gallery-shop-02.jpg', [
        ('Ювелирный салон', 'Витрины для демонстрации украшений.', 'gallery-shop-02.jpg'),
        ('Торговый зал', 'Открытые зоны для покупателей.', 'store.jpg'),
        ('Полки с подсветкой', 'Свет помогает выделить ассортимент.', 'gallery-shop-01.jpg'),
        ('Островная витрина', 'Демонстрация товара в центре помещения.', 'retail.jpg'),
    ]),
    ('biznes-prilavki.html', 'Прилавки и кассовые зоны', 'Рабочие поверхности и мебель для обслуживания покупателей.', 'service-counter.jpg', [
        ('Стеклянный прилавок', 'Видимый товар и удобная рабочая зона.', 'service-counter.jpg'),
        ('Торговый островок', 'Компактное место для продажи и общения.', 'service-kiosk.jpg'),
        ('Кассовая зона', 'Место для оборудования и демонстрации товара.', 'gallery-shop-01.jpg'),
        ('Зона консультации', 'Витрины рядом с местами для покупателей.', 'gallery-shop-02.jpg'),
    ]),
    ('biznes-stellazhi.html', 'Стеллажи и экспозиции', 'Мебель для выкладки и навигации по торговому залу.', 'gallery-shop-01.jpg', [
        ('Полки с подсветкой', 'Пристенные секции для товара.', 'gallery-shop-01.jpg'),
        ('Открытые стеллажи', 'Ассортимент хорошо виден покупателю.', 'store.jpg'),
        ('Островная выкладка', 'Центральная конструкция в торговом зале.', 'retail.jpg'),
        ('Экспозиция магазина', 'Ритм полок и выделенные зоны товара.', 'gallery-shop-02.jpg'),
    ]),
    ('biznes-pavilony.html', 'Торговые павильоны', 'Компактные торговые форматы и островки.', 'service-kiosk.jpg', [
        ('Островок в торговом центре', 'Открытый формат с подсветкой витрин.', 'service-kiosk.jpg'),
        ('Компактный магазин', 'Мебель для небольшого торгового помещения.', 'gallery-shop-01.jpg'),
        ('Торговая композиция', 'Прилавки и витрины в едином пространстве.', 'retail.jpg'),
        ('Витринная зона', 'Презентация товара и место для консультации.', 'gallery-shop-02.jpg'),
    ]),
    ('biznes-ofisnaya-mebel.html', 'Офисная мебель', 'Рабочие места и мебель для командной работы.', 'office.jpg', PHOTO_SETS['ofis']),
    ('biznes-resepshen.html', 'Ресепшен и зоны ожидания', 'Мебель для встречи посетителей.', 'reception.jpg', [
        ('Зона приёма', 'Первый контакт с посетителем.', 'reception.jpg'),
        ('Рабочее место администратора', 'Стол и места для общения.', 'gallery-office-02.jpg'),
        ('Зона ожидания', 'Мебель для посетителей рядом с рабочей зоной.', 'office.jpg'),
        ('Стойка обслуживания', 'Рабочая поверхность и хранение.', 'gallery-office-01.jpg'),
    ]),
]


def project_detail(title, lead, cover, items, parent_file, parent_label, section):
    body = intro(section, f'{title}<br><em>в деталях.</em>', f'{lead} Здесь пока четыре временных визуальных ориентира — не выполненные работы компании.', cover, title)
    body = body.replace('class="page-hero"', 'class="page-hero gallery-hero"', 1)
    body = body.replace(f'<span>/</span>{title}</div>', f'<span>/</span><a href="{parent_file}">{parent_label}</a><span>/</span>{title}</div>', 1)
    body += f'<section class="section wrap gallery-section"><a class="back-link" href="{parent_file}">← Все направления: {parent_label.lower()}</a>'
    body += section_head('ПОДБОРКА ДЕМО', 'Идеи для<br><em>вашего проекта.</em>', 'Нажмите на фотографию, чтобы рассмотреть её крупнее. Реальные проекты и описания добавим после получения материалов клиента.')
    body += '<div class="detail-grid">'
    for number, (item_title, item_text, image) in enumerate(items, 1):
        body += f'''<article class="detail-card"><button class="gallery-open" type="button" data-image="assets/{image}" data-caption="{item_title}" aria-label="Увеличить изображение: {item_title}"><img src="assets/{image}" alt="{item_title} — временная иллюстрация" loading="lazy"><span class="gallery-zoom" aria-hidden="true">↗</span></button><div class="detail-card-text"><span class="example-tag">{number:02d} / Иллюстрация · не работа компании</span><h3>{item_title}</h3><p>{item_text}</p></div></article>'''
    body += f'</div><div class="gallery-bottom"><a href="{parent_file}">← Вернуться к направлениям</a><button class="inline-cta open-modal" data-topic="{title}">Узнать стоимость ↗</button></div></section>'
    if title == 'Кухни на заказ':
        body += '''<section class="related-section"><div class="wrap related-layout"><img src="assets/gallery-facade-01.jpg" alt="Пример кухонных фасадов" loading="lazy"><div><span class="section-label">ЕЩЁ В ЭТОМ НАПРАВЛЕНИИ</span><h2>Кухонные<br><em>фасады.</em></h2><p>Посмотрите, как материалы и цвет меняют характер кухни.</p><a class="btn btn-dark" href="doma-kuhonnye-fasady.html">Посмотреть фасады <span>↗</span></a></div></div></section>'''
    body += cta('Сделаем решение<br>под вашу задачу.', 'Покажите понравившийся пример и расскажите о своём пространстве.', title)
    body += '''<dialog class="gallery-dialog" id="gallery-dialog" aria-label="Просмотр фотографии"><button class="gallery-close" type="button" aria-label="Закрыть фотографию">×</button><img src="" alt=""><p></p></dialog>'''
    return body


def cta(title, text, topic):
    return f'''<section class="inner-cta"><div class="wrap inner-cta-content"><div><span class="section-label">ОБСУДИМ ЗАДАЧУ</span><h2>{title}</h2><p>{text}</p></div><div><button class="btn btn-light open-modal" data-topic="{topic}">Оставить заявку <span>↗</span></button><a href="{TEL}">Или позвонить: {PHONE}</a></div></div></section>'''


home_body = intro('01 / МЕБЕЛЬ ДЛЯ ДОМА', 'Мебель для дома<br><em>под вашу жизнь.</em>', 'Кухни, шкафы и встроенные решения по индивидуальным размерам. Используем пространство с толком и сохраняем цельный вид интерьера.', 'hero.jpg', 'Мебель для дома')
home_body += '<section class="section wrap page-intro">' + section_head('НАПРАВЛЕНИЯ', 'Форма следует<br><em>за пространством.</em>', 'Выберите вид мебели и откройте подборку примеров. Конструкцию, наполнение и отделку подберём под вашу задачу.') + '<div class="catalog-grid">'
home_body += category('01', 'Кухни на заказ', 'Прямые, угловые, с островом или без. Продумываем хранение, рабочие зоны и место для техники.', 'kitchen.jpg', 'Современная кухня, временная иллюстрация', 'doma-kuhni.html')
home_body += category('02', 'Встроенные шкафы', 'Используем нишу, всю высоту стены или сложную геометрию помещения. Распашные фасады и двери купе.', 'wardrobe-built-in.jpg', 'Современный встроенный шкаф, временная иллюстрация', 'doma-vstroennye-shkafy.html')
home_body += category('03', 'Гардеробные и прихожие', 'Открытые и закрытые системы хранения, зоны для одежды, обуви и повседневных вещей.', 'wardrobe-niche.jpg', 'Современная гардеробная, временная иллюстрация', 'doma-garderobnye.html')
home_body += category('04', 'Мебель для комнат', 'Стеллажи, тумбы, рабочие места и другие корпусные конструкции в едином стиле.', 'living.jpg', 'Интерьер гостиной, временная иллюстрация', 'doma-mebel-dlya-komnat.html')
home_body += category('05', 'Мансардные шкафы', 'Решения под скат крыши, перепады высот и нестандартные углы.', 'wardrobe-attic.jpg', 'Гардеробная под скатной крышей, временная иллюстрация', 'doma-mansardnye-shkafy.html')
home_body += category('06', 'Раздвижные системы', 'Шкафы купе и перегородки с наполнением под конкретные вещи и размеры комнаты.', 'wardrobe-gallery.jpg', 'Шкаф с раздвижными стеклянными дверями, временная иллюстрация', 'doma-razdvizhnye-sistemy.html')
home_body += '</div></section>'
home_body += '<section class="info-band"><div class="wrap info-band-grid"><div><span class="section-label">ПОЧЕМУ НА ЗАКАЗ</span><h2>Мебель, которая<br><em>не спорит с домом.</em></h2></div><div><p>Индивидуальный проект помогает задействовать сложные зоны, выбрать нужное количество хранения и связать мебель с архитектурой помещения.</p><ul><li>Точные размеры под помещение</li><li>Наполнение под ваши привычки</li><li>Отделка под интерьер</li><li>Единая композиция вместо случайных модулей</li></ul></div></div></section>'
home_body += cta('Есть помещение<br>и идея?', 'Расскажите о планировке и желаемой мебели — обсудим следующий шаг.', 'Мебель для дома')


business_body = intro('02 / МЕБЕЛЬ ДЛЯ ПРЕДПРИЯТИЙ', 'Мебель, которая<br><em>работает на бизнес.</em>', 'Торговое оборудование, витрины и офисная мебель под формат помещения, поток людей и задачи команды.', 'retail.jpg', 'Мебель для бизнеса')
business_body += '<section class="section wrap">' + section_head('ЧТО ИЗГОТАВЛИВАЕМ', 'Для торгового зала,<br><em>офиса и сервиса.</em>', 'Выберите тип оборудования и посмотрите примеры. Проектируем мебель по размерам помещения и функциональным требованиям.') + '<div class="catalog-grid">'
business_body += category('01', 'Витрины со стеклом', 'Для демонстрации товаров: разные форматы остекления, хранения и подсветки обсуждаются в проекте.', 'gallery-shop-02.jpg', 'Стеклянные витрины ювелирного салона, временная иллюстрация', 'biznes-vitriny.html')
business_body += category('02', 'Прилавки и кассовые зоны', 'Рабочая поверхность, место для оборудования и удобная зона обслуживания покупателей.', 'service-counter.jpg', 'Торговый прилавок, временная иллюстрация', 'biznes-prilavki.html')
business_body += category('03', 'Стеллажи и экспозиции', 'Пристенные, островные и другие конструкции для выкладки товара.', 'gallery-shop-01.jpg', 'Стеллажи магазина, временная иллюстрация', 'biznes-stellazhi.html')
business_body += category('04', 'Торговые павильоны', 'Комплексное мебельное оснащение небольших торговых форматов и островков.', 'service-kiosk.jpg', 'Торговый островок, временная иллюстрация', 'biznes-pavilony.html')
business_body += category('05', 'Офисная мебель', 'Рабочие столы, шкафы, зоны хранения, переговорные и мебель для общих пространств.', 'office.jpg', 'Офисная мебель, временная иллюстрация', 'biznes-ofisnaya-mebel.html')
business_body += category('06', 'Ресепшен и зоны ожидания', 'Стойки приёма, мебель для посетителей и организованное хранение документов.', 'reception.jpg', 'Офисная зона, временная иллюстрация', 'biznes-resepshen.html')
business_body += '</div></section>'
business_body += '<section class="sector-section"><div class="wrap">' + section_head('ДЛЯ КОГО', 'Разные отрасли.<br><em>Разные сценарии.</em>', 'При проектировании учитываются товар, сценарий обслуживания и характер пространства.') + '<div class="sector-grid"><article><span>01</span><h3>Аптеки</h3><p>Витрины, кассовые зоны, стеллажи и мебель для хранения.</p></article><article><span>02</span><h3>Магазины</h3><p>Выкладка товара, прилавки, островные конструкции и павильоны.</p></article><article><span>03</span><h3>Ювелирные салоны</h3><p>Остеклённые витрины и мебель для презентации ассортимента.</p></article><article><span>04</span><h3>Банки и офисы</h3><p>Рабочие места, клиентские и переговорные зоны, системы хранения.</p></article></div><p class="sector-note">Перечень отраслей показывает возможные направления работы, а не список подтверждённых клиентов или выполненных объектов.</p></div></section>'
business_body += cta('Оснащаете новое<br>пространство?', 'Расскажите о помещении и задачах. Обсудим состав оборудования и расчёт.', 'Мебель для предприятий')


about_body = intro('04 / О КОМПАНИИ', 'Производство<br><em>под вашу задачу.</em>', '«Производство и точка» — мебель под заказ из Октябрьского для дома и бизнеса.', 'reception.jpg', 'О компании')
about_body += '<section class="section wrap about-layout"><div>' + section_head('НАШ ПОДХОД', 'От задачи —<br><em>к решению.</em>', '') + '</div><div class="about-text"><p>Компания занимается корпусной мебелью для дома, а также мебелью и торговым оборудованием для предприятий. Это кухни, встроенные шкафы, витрины, павильоны и другие конструкции по индивидуальному проекту.</p><p>Нестандартные помещения и особые требования к функциональности — повод начать с обсуждения, а не подбирать готовый модуль.</p><div class="about-facts"><div><b>2</b><span>основных направления</span></div><div><b>4</b><span>региона и города в географии запросов</span></div></div></div></section>'
about_body += '<section class="info-band"><div class="wrap info-band-grid"><div><span class="section-label">КАК РАБОТАЕМ</span><h2>Понятный путь<br><em>от идеи до мебели.</em></h2></div><div><ol><li><b>Обсуждаем задачу</b><span>Назначение мебели, размеры и пожелания.</span></li><li><b>Уточняем проект</b><span>Конструкцию, материалы, наполнение и стоимость.</span></li><li><b>Изготавливаем</b><span>После согласования параметров заказа.</span></li><li><b>Устанавливаем</b><span>С учётом условий конкретного объекта.</span></li></ol></div></div></section>'
about_body += '<section class="section wrap">' + section_head('ГЕОГРАФИЯ', 'Работаем за пределами<br><em>одного города.</em>', 'Базируемся в Октябрьском. Рассматриваем запросы из Башкортостана, Самары, Казани и Оренбурга. Условия выезда уточняются индивидуально.') + '<div class="geo-cities"><span>Башкортостан</span><span>Самара</span><span>Казань</span><span>Оренбург</span></div></section>'
about_body += cta('Обсудим ваш<br>проект?', 'Расскажите, какую мебель хотите заказать.', 'О компании — обсудить проект')


contacts_body = '''<section class="contact-hero"><div class="wrap"><div class="breadcrumb"><a href="index.html">Главная</a><span>/</span>Контакты</div><div class="section-label">05 / КОНТАКТЫ</div><h1>Давайте<br><em>обсудим задачу.</em></h1><p>Расскажите о проекте по телефону. Адрес электронной почты и ссылки на мессенджеры добавим после получения данных от клиента.</p></div></section><section class="section wrap contact-grid"><div><span class="section-label">ТЕЛЕФОН</span><a class="big-phone" href="tel:+79191516995">+7 (919) 151-69-95</a><span class="section-label">ГОРОД</span><p>Октябрьский, Республика Башкортостан</p><span class="section-label">ГЕОГРАФИЯ ЗАКАЗОВ</span><p>Башкортостан, Самара, Казань, Оренбург — условия обсуждаются индивидуально.</p></div><div class="contact-panel"><h2>Начнём с<br><em>вашей идеи.</em></h2><p>Сообщите назначение мебели, примерные размеры и город. Это поможет начать разговор предметно.</p><a class="btn btn-dark" href="tel:+79191516995">Позвонить <span>↗</span></a><button class="inline-cta open-modal" data-topic="Обсудить проект">Открыть форму заявки ↗</button><small>Форма пока работает в демонстрационном режиме и не отправляет данные.</small></div></section><section class="section wrap requisites" id="requisites"><span class="section-label">РЕКВИЗИТЫ</span><h2>Данные компании</h2><dl><div><dt>Юридическое лицо</dt><dd>ООО «ПРОИЗВОДСТВО И ТОЧКА»</dd></div><div><dt>ИНН / КПП</dt><dd>0269048538 / 026901001</dd></div><div><dt>ОГРН</dt><dd>12502000192155</dd></div><div><dt>Расчётный счёт</dt><dd>40702810729890000447</dd></div><div><dt>Корреспондентский счёт</dt><dd>30101810200000000824</dd></div><div><dt>БИК</dt><dd>042202824</dd></div><div><dt>Банк</dt><dd>Филиал «Нижегородский» АО «Альфа-Банк»</dd></div><div><dt>Юридический и фактический адрес</dt><dd>452613, Республика Башкортостан, г. Октябрьский, 35-й микрорайон, д. 14, кв. 53</dd></div><div><dt>Генеральный директор</dt><dd>Улитин Константин Владимирович</dd></div><div><dt>Идентификатор ЭДО</dt><dd>2AE8DB70558-5238-4F77-834B-346DA6865B47</dd></div></dl></section>'''


pages = {
    'mebel-dlya-doma.html': ('Мебель для дома на заказ в Октябрьском', 'Кухни, встроенные шкафы, гардеробные и нестандартная корпусная мебель по индивидуальным размерам.', 'home-furniture', home_body),
    'mebel-dlya-biznesa.html': ('Мебель для предприятий и торговое оборудование', 'Витрины, торговые павильоны, прилавки и офисная мебель для магазинов, аптек, банков и офисов.', 'business', business_body),
    'o-kompanii.html': ('О компании', 'Производство и точка — мебель и торговое оборудование по индивидуальному заказу в Октябрьском.', 'about', about_body),
    'contacts.html': ('Контакты и реквизиты', 'Телефон и реквизиты ООО «ПРОИЗВОДСТВО И ТОЧКА» в Октябрьском.', 'contacts', contacts_body),
}
for filename, title, lead, cover, items in HOME_GALLERIES:
    parent_file = 'doma-kuhni.html' if filename == 'doma-kuhonnye-fasady.html' else 'mebel-dlya-doma.html'
    parent_label = 'Кухни на заказ' if filename == 'doma-kuhonnye-fasady.html' else 'Для дома'
    pages[filename] = (
        f'{title} — примеры решений',
        f'Демонстрационная подборка: {title.lower()}. Стоковые изображения, не работы компании.',
        'home-furniture',
        project_detail(title, lead, cover, items, parent_file, parent_label, '01 / МЕБЕЛЬ ДЛЯ ДОМА'),
    )
for filename, title, lead, cover, items in BUSINESS_GALLERIES:
    pages[filename] = (
        f'{title} — примеры решений',
        f'Демонстрационная подборка: {title.lower()}. Стоковые изображения, не работы компании.',
        'business',
        project_detail(title, lead, cover, items, 'mebel-dlya-biznesa.html', 'Для бизнеса', '02 / МЕБЕЛЬ ДЛЯ ПРЕДПРИЯТИЙ'),
    )
for filename, (title, description, active, body) in pages.items():
    (ROOT / filename).write_text(page(title, description, active, body), encoding='utf-8')

# Старые адреса остаются рабочими для уже отправленных ссылок.
legacy = {
    'projects-kuhni.html': 'doma-kuhni.html',
    'projects-fasady.html': 'doma-kuhonnye-fasady.html',
    'projects-shkafy.html': 'doma-vstroennye-shkafy.html',
    'projects-gostinaya.html': 'doma-mebel-dlya-komnat.html',
    'projects-magaziny.html': 'biznes-stellazhi.html',
    'projects-ofis.html': 'biznes-ofisnaya-mebel.html',
}
for filename, target in legacy.items():
    (ROOT / filename).write_text(
        f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><meta http-equiv="refresh" content="0;url={target}"><title>Страница перемещена — {COMPANY}</title></head><body><main><h1>Страница перемещена</h1><p><a href="{target}">Открыть новую подборку</a></p><p><a href="{TEL}">{PHONE}</a></p></main></body></html>',
        encoding='utf-8',
    )
(ROOT / 'projects.html').write_text(
    page('Выберите направление', 'Примеры решений находятся в разделах мебели для дома и бизнеса.', 'home',
         '<section class="contact-hero"><div class="wrap"><h1>Примеры теперь<br><em>внутри направлений.</em></h1><p>Выберите нужный тип мебели и откройте подборку прямо из карточки услуги.</p><div class="legacy-choices"><a class="btn btn-dark" href="mebel-dlya-doma.html">Мебель для дома ↗</a><a class="btn btn-dark" href="mebel-dlya-biznesa.html">Для бизнеса ↗</a></div></div></section>'),
    encoding='utf-8',
)

# Главная сохраняет исходную композицию, но использует общую навигацию и контакты.
index_file = ROOT / 'index.html'
index = index_file.read_text(encoding='utf-8')
index = re.sub(r'<div class="demo-strip">.*?</header>', header('home'), index, count=1, flags=re.S)
index = re.sub(r'<footer class="footer[^"]*">.*?</footer>', footer(), index, count=1, flags=re.S)
index = re.sub(r'<dialog class="modal".*?</dialog>', modal(), index, count=1, flags=re.S)
index = index.replace('href="#home"', 'href="mebel-dlya-doma.html"').replace('href="#business"', 'href="mebel-dlya-biznesa.html"')
index = index.replace('<a class="text-link light-link" href="mebel-dlya-doma.html">', '<a class="text-link light-link" href="#directions">')
index = index.replace('Обсудить мебель для дома', 'Подробнее о мебели для дома')
index = index.replace('Обсудить оборудование', 'Подробнее об оборудовании')
index = index.replace('<button class="btn btn-dark open-modal" data-topic="Мебель для дома">Подробнее о мебели для дома <span>↗</span></button>', '<a class="btn btn-dark" href="mebel-dlya-doma.html">Подробнее о мебели для дома <span>↗</span></a>')
index = index.replace('<button class="btn btn-outline open-modal" data-topic="Оборудование для бизнеса">Подробнее об оборудовании <span>↗</span></button>', '<a class="btn btn-outline" href="mebel-dlya-biznesa.html">Подробнее об оборудовании <span>↗</span></a>')
index = index.replace('<link rel="stylesheet" href="styles.css">', '<link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="pages.css">') if 'pages.css' not in index else index
index_file.write_text(index, encoding='utf-8')
