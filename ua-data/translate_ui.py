"""Translate the Navigator's Angular templates into Ukrainian.

Three kinds of replacement, applied to nav-app/src/app/**/*.html:
  TEXT  - whole text nodes (whitespace-insensitive), but never inside icon
          elements (<mat-icon>, <span class="material-icons...">), whose text
          is an icon name, not words;
  ATTR  - values of matTooltip / placeholder / title / label attributes;
  RAW   - exact substrings, for strings inside Angular bindings.
The script is idempotent: running it twice changes nothing more.
Prints every key that matched nothing, so typos are visible.

Usage: python3 -I translate_ui.py <nav-app/src/app>
"""
import os, re, sys

TEXT = {
    # --- tabs: header, new-tab page ---
    'help': 'довідка',
    'changelog': 'зміни',
    'Start': 'Почати',
    'Create New Layer': 'Створити новий шар',
    'Create a new empty layer': 'Створити новий порожній шар',
    'Select a domain': 'Виберіть фреймворк',
    'Select a version': 'Виберіть версію',
    'More Options': 'Додаткові параметри',
    'Create layer from version': 'Створити шар із версії',
    'Create layer from bundle': 'Створити шар зі STIX-набору',
    'Collection or STIX bundle URL': 'URL колекції чи STIX-набору',
    'Bundle version number': 'Номер версії набору',
    'Bundle domain': 'Фреймворк (домен) набору',
    'Domain identifier (e.g. defending-iaas)': 'Ідентифікатор домену (напр. defending-iaas)',
    'ATT&CK version (e.g. 12)': 'Версія даних (напр. 12)',
    'Open Existing Layer': 'Відкрити наявний шар',
    'Load a layer from your computer or a URL': "Завантажити шар з комп'ютера або за URL",
    'Upload from local': "Завантажити з комп'ютера",
    'Load from URL': 'Завантажити за URL',
    'OR': 'АБО',
    'go': 'відкрити',
    'Create Layer from Other Layers': 'Створити шар з інших шарів',
    'Select the domain for the new layer. Only layers of the same domain and version can be merged.':
        'Виберіть фреймворк для нового шару. Об’єднувати можна лише шари одного фреймворку й однієї версії.',
    'domain': 'фреймворк',
    'score expression': 'вираз для балів',
    '. Leave blank to initialize scores to 0. Here\'s a list of available layer variables:':
        '. Залиште порожнім, щоб усі бали дорівнювали 0. Доступні змінні шарів:',
    'Use constants (numbers) and layer variables (yellow, above) to write an expression for the initial value of scores in the new layer. A full list of supported operations can be found':
        'Використовуйте сталі (числа) й змінні шарів (жовті, вище), щоб записати вираз для початкових балів нового шару. Повний перелік підтримуваних операцій можна знайти',
    'here': 'тут',
    'Select which layer to import comments from. Leave blank to initialize with no comments.':
        'Виберіть шар, з якого взяти коментарі. Залиште порожнім, щоб почати без коментарів.',
    'Select which layer to import enabled/disabled states from. Leave blank to initialize all to enabled.':
        'Виберіть шар, з якого взяти стан «увімкнено/вимкнено». Залиште порожнім, щоб усі техніки були ввімкнені.',
    'Select which layer to import filters from. Leave blank to initialize with no filters.':
        'Виберіть шар, з якого взяти фільтри. Залиште порожнім, щоб почати без фільтрів.',
    'Select which layer to import manually assigned colors from. Leave blank to initialize with no colors.':
        'Виберіть шар, з якого взяти вручну призначені кольори. Залиште порожнім, щоб почати без кольорів.',
    'Select which layer to import technique links from. Leave blank to initialize without links.':
        'Виберіть шар, з якого взяти посилання технік. Залиште порожнім, щоб почати без посилань.',
    'Select which layer to import technique metadata from. Leave blank to initialize without metadata.':
        'Виберіть шар, з якого взяти метадані технік. Залиште порожнім, щоб почати без метаданих.',
    'Select which layer to import the legend from. Leave blank to initialize with an empty legend.':
        'Виберіть шар, з якого взяти легенду. Залиште порожнім, щоб почати з порожньою легендою.',
    'Select which layer to import the scoring gradient from. Leave blank to initialize with the default scoring gradient.':
        'Виберіть шар, з якого взяти градієнт балів. Залиште порожнім, щоб узяти стандартний градієнт.',
    'Select layers to inherit properties from': 'Виберіть шари, з яких успадкувати властивості',
    'gradient': 'градієнт',
    'coloring': 'кольори',
    'comments': 'коментарі',
    'states': 'стани',
    'filters': 'фільтри',
    'legend': 'легенда',
    'links': 'посилання',
    'metadata': 'метадані',
    'none': 'немає',
    'Create layer': 'Створити шар',
    'Create Customized Navigator': 'Створити налаштований навігатор',
    'Create a hyperlink to a customized ATT&CK Navigator': 'Створити посилання на навігатор зі своїми налаштуваннями',
    'Navigator Features': 'Можливості навігатора',
    'Default Layers': 'Шари за замовчуванням',
    'Enter the URLs of layers hosted on the web. The custom navigator will open these layers by default.':
        'Вкажіть URL шарів, розміщених в інтернеті. Налаштований навігатор відкриватиме їх одразу.',
    'default layer {{ i + 1 }}': 'шар за замовчуванням {{ i + 1 }}',
    'custom navigator url': 'URL налаштованого навігатора',
    'copy': 'копіювати',
    'copied': 'скопійовано',
    'add': 'додати',
    'remove': 'видалити',
    'Dismiss': 'Закрити',
    'WARNING': 'УВАГА',
    'WARNING:': 'УВАГА:',
    'Outdated Layer': 'Застарілий шар',
    'The uploaded layer version ({{ data.objVersion }}) does not match Navigator\'s layer version ({{ data.globalVersion }}). The layer configuration may not be fully restored.':
        'Версія завантаженого шару ({{ data.objVersion }}) не збігається з версією шарів навігатора ({{ data.globalVersion }}). Налаштування шару можуть відновитися не повністю.',
    'View the latest Layer File Format specification and the changelog for more information:':
        'Докладніше — в актуальній специфікації формату файлу шару і в журналі змін:',
    'Layer File Format v{{ data.globalVersion }}': 'Формат файлу шару v{{ data.globalVersion }}',
    'Changelog': 'Журнал змін',
    '*Note: ATT&CK Versions prior to v{{ minimumSupportedVersion }} are not supported by Navigator v{{ navVersion }}.':
        '*Примітка: версії даних, старші за v{{ minimumSupportedVersion }}, навігатор v{{ navVersion }} не підтримує.',
    'The ATT&CK Navigator is a web-based tool for annotating and exploring ATT&CK matrices. It can be used to visualize defensive coverage, red/blue team planning, the frequency of detected techniques, and more.':
        'DISARM Navigator — вебінструмент для перегляду й позначання матриць DISARM. У ньому зручно розбирати інцидент: фарбувати знайдені техніки, ставити бали, додавати коментарі й посилання на докази, а потім експортувати шар у JSON, Excel чи SVG.',
    'theme ▾': 'тема ▾',
    'light': 'світла',
    'dark': 'темна',
    'use system': 'як у системі',
    'We’ve detected that you are using the Safari browser. As of Navigator version':
        'Схоже, ви користуєтеся браузером Safari. Починаючи з версії навігатора',
    ', Safari versions 13 and below are not supported due to an unfixable freeze that can occur when selecting a layer tab.':
        ', Safari 13 і старіші не підтримуються: під час вибору вкладки шару браузер може зависнути.',
    'We recommend you use Chrome or Firefox instead. You can continue to use the Navigator in Safari (versions 13 and below), but you may lose work if the application freezes.':
        'Радимо скористатися Chrome чи Firefox. Працювати в Safari 13 і старших можна, але якщо програма зависне, незбережену роботу буде втрачено.',

    # --- data-table: toolbar ---
    'Selection Controls': 'Виділення',
    'Layer Controls': 'Шар',
    'Technique Controls': 'Техніки',
    'Show Control Labels': 'Показати підписи кнопок',
    'Included Controls:': 'Кнопки на панелі:',
    'Options': 'Параметри',
    'Deselect {{ this.viewModel.getSelectedTechniqueCount() }} Techniques': 'Зняти виділення ({{ this.viewModel.getSelectedTechniqueCount() }})',
    'select techniques across tactics': 'виділяти техніку в усіх колонках, де вона є',
    'select sub-techniques with parent': 'виділяти підтехніки разом із батьківською технікою',
    'select only visible techniques': 'виділяти лише видимі техніки',
    'Data does not include {{ filter }}': 'У даних немає {{ filter }}',
    'Only download annotations on visible techniques': 'Зберігати анотації лише видимих технік',
    'download all layers as json': 'зберегти всі шари як JSON',
    'download single layer as json': 'зберегти цей шар як JSON',
    'export all layers to excel': 'експортувати всі шари в Excel',
    'export single layer to excel': 'експортувати цей шар в Excel',
    'render layer to SVG': 'зберегти шар як зображення SVG',
    'A-Z Ascending': 'За назвою: А–Я',
    'A-Z Descending': 'За назвою: Я–А',
    'Numerically Ascending': 'За балом: зростання',
    'Numerically Descending': 'За балом: спадання',
    'Hide Disabled': 'Сховати вимкнені',
    'Show Disabled': 'Показати вимкнені',
    'Expand All Sub-techniques': 'Розгорнути всі підтехніки',
    'Expand Annotated Sub-techniques': 'Розгорнути підтехніки з анотаціями',
    'Collapse Sub-techniques': 'Згорнути підтехніки',
    'Scoring Gradient': 'Градієнт балів',
    'presets': 'готові',
    'Low value:': 'Нижнє значення:',
    'High value:': 'Верхнє значення:',
    'add another color': 'додати колір',
    'Tactic Row Background': 'Тло рядка з назвами колонок',
    'no color': 'без кольору',
    'toggle state': 'увімкнути / вимкнути',
    'background color': 'колір тла',
    'score': 'бал',
    'not a number': 'не число',
    'comment': 'коментар',
    'link': 'посилання',
    'clear annotations on selected': 'очистити анотації виділених',
    'Clear': 'Очистити',
    'Add Item': 'Додати пункт',
    'clear': 'очистити',
    'remove legend item': 'видалити пункт легенди',
    'Export': 'Експорт',
    'export': 'експорт',
    'show': 'показати',
    'settings': 'налаштування',
    'search': 'пошук',
    'scoring': 'бали',
    'search & multiselect': 'пошук і виділення',
    'selection behavior': 'поведінка виділення',
    'selection control settings': 'налаштування виділення',
    'layer settings': 'налаштування шару',
    'layer control settings': 'налаштування кнопок шару',
    'technique control settings': 'налаштування кнопок технік',
    'color setup': 'кольори',
    '{{ this.viewModel.modifiedHiddenTechniques() }} hidden technique has annotations':
        'прихована техніка з анотаціями: {{ this.viewModel.modifiedHiddenTechniques() }}',
    '{{ this.viewModel.modifiedHiddenTechniques() }} hidden techniques have annotations':
        'прихованих технік з анотаціями: {{ this.viewModel.modifiedHiddenTechniques() }}',
    'blue to red': 'від синього до червоного',
    'green to red': 'від зеленого до червоного',
    'red to blue': 'від червоного до синього',
    'red to green': 'від червоного до зеленого',
    'transparent to blue': 'від прозорого до синього',
    'transparent to red': 'від прозорого до червоного',

    # --- layer settings ---
    'Layer Information': 'Про шар',
    'Name': 'Назва',
    'Description': 'Опис',
    'Domain': 'Фреймворк',
    'Version': 'Версія',
    'Metadata': 'Метадані',
    'Links': 'Посилання',
    'Labels': 'Мітки',
    'Matrix Layout': 'Вигляд матриці',
    'show IDs': 'показувати ID',
    'show names': 'показувати назви',
    'Aggregate Scores': 'Сукупні бали',
    'show aggregate scores': 'показувати сукупні бали',
    'count unscored techniques as 0': 'вважати техніки без балу як 0',
    'Aggregate Function': 'Функція підсумку',
    'Close': 'Закрити',

    # --- search & multiselect ---
    'Search': 'Пошук',
    'Search Settings': 'Де шукати',
    'Techniques ({{ techniqueResults.length }})': 'Техніки ({{ techniqueResults.length }})',
    'Data Components ({{ stixDataComponentLabels.length }})': 'Компоненти даних ({{ stixDataComponentLabels.length }})',
    'no results for techniques': 'технік не знайдено',
    'no results for data sources': 'джерел даних не знайдено',
    'no results for {{ stixType.label }}': 'нічого не знайдено: {{ stixType.label }}',
    'select': 'виділити',
    'deselect': 'зняти виділення',
    'select all': 'виділити все',
    'deselect all': 'зняти все виділення',
    'view': 'відкрити',

    # --- context menu ---
    'add to selection': 'додати до виділення',
    'remove from selection': 'прибрати з виділення',
    'select all techniques in tactic': 'виділити всі техніки колонки',
    'deselect all techniques in tactic': 'зняти виділення в колонці',
    'select annotated': 'виділити з анотаціями',
    'select unannotated': 'виділити без анотацій',
    'invert selection': 'інвертувати виділення',
    'view technique': 'відкрити опис техніки',
    'view tactic': 'відкрити опис колонки (тактики)',
    'pin/unpin tooltip': 'закріпити / відкріпити підказку',

    # --- tooltip ---
    'Score:': 'Бал:',
    'Comment:': 'Коментар:',
    'Disabled': 'Вимкнено',
    'Aggregate Score ({{ viewModel.layout.aggregateFunction }}):': 'Сукупний бал ({{ viewModel.layout.aggregateFunction }}):',
    'unpin': 'відкріпити',

    # --- list input ---
    'add a divider': 'додати розділювач',
    'remove divider': 'прибрати розділювач',
    'add {{ config.type }}': 'додати: {{ config.type }}',

    # --- svg export ---
    'Warning: this interface is not fully compatible with your browser. For best results please switch to Edge, Chrome, or Firefox.':
        'Увага: цей інтерфейс не повністю сумісний з вашим браузером. Для кращого результату відкрийте його в Edge, Chrome чи Firefox.',
    'loading...': 'завантаження…',
    'download SVG': 'зберегти SVG',
    'display settings': 'що показувати',
    'image size': 'розмір зображення',
    'orientation': 'орієнтація',
    'Portrait': 'Книжкова',
    'Landscape': 'Альбомна',
    'size': 'розмір',
    'Custom': 'Свій',
    'Small: 11x17': 'Малий: 11x17',
    'Medium: 18x24': 'Середній: 18x24',
    'Large 24x36': 'Великий: 24x36',
    'US Letter: 8.5x11': 'US Letter: 8.5x11',
    'US Legal: 8.5x14': 'US Legal: 8.5x14',
    'width': 'ширина',
    'height': 'висота',
    'header height': 'висота заголовка',
    'toggle measurement unit': 'змінити одиниці виміру',
    'font': 'шрифт',
    'font size': 'розмір шрифту',
    'auto-fit font size': 'підібрати розмір шрифту',
    'cell text is overflowing': 'текст не вміщається в клітинку',
    'text': 'текст',
    'theme': 'тема',
    'show header': 'показати заголовок',
    'show about': 'показати опис шару',
    'show domain': 'показати фреймворк',
    'show filters': 'показати фільтри',
    'show legend': 'показати легенду',
    'show gradient score': 'показати градієнт балів',
    'dock legend in header': 'легенда в заголовку',
    'legend X position': 'легенда: позиція X',
    'legend Y position': 'легенда: позиція Y',
    'legend width': 'легенда: ширина',
    'legend height': 'легенда: висота',
    'cell border': 'рамка клітинки',
    'sub-techniques': 'підтехніки',
    'show all': 'показати всі',
    'show none': 'сховати всі',
    'show expanded': 'як розгорнуто',

    # --- version upgrade / layer upgrade ---
    'Upgrade layer version?': 'Оновити версію шару?',
    'The layer "{{ layerName }}" uses an outdated version of ATT&CK (v{{ vmVersion }}). Do you want to open the workflow to upgrade this layer to ATT&CK v{{ currVersion }}?':
        'Шар «{{ layerName }}» використовує застарілу версію даних (v{{ vmVersion }}). Відкрити майстер оновлення шару до версії v{{ currVersion }}?',
    'This version is not supported by Navigator v{{ navVersion }} and must be upgraded for use.':
        'Навігатор v{{ navVersion }} не підтримує цю версію — шар треба оновити.',
    'Yes': 'Так',
    'No': 'Ні',
    'Layer Upgrade': 'Оновлення шару',
    'Overview': 'Огляд',
    'Review techniques which have been added, changed, replaced, or removed from the knowledge base since ATT&CK v{{ compareTo.version }} and update your Navigator layer to reflect these changes.':
        'Перегляньте техніки, які додали, змінили, замінили чи вилучили після версії v{{ compareTo.version }}, і оновіть свій шар відповідно до цих змін.',
    'View Versions of ATT&CK': 'Версії даних',
    'ATT&CK v{{ compareTo.version }}': 'v{{ compareTo.version }}',
    'ATT&CK v{{ viewModel.version }}': 'v{{ viewModel.version }}',
    'ATT&CK v{{ viewModel.version }})': 'v{{ viewModel.version }})',
    '(ATT&CK v{{ compareTo.version }}': '(v{{ compareTo.version }}',
    'show annotated techniques only': 'лише техніки з анотаціями',
    'Review {{ getHeader(section) }}': 'Перегляд: {{ getHeader(section) }}',
    'Reviewed {{ countReviewed(section) }}/{{ sectionLength(section) }} techniques':
        'Переглянуто технік: {{ countReviewed(section) }}/{{ sectionLength(section) }}',
    'No objects to review': 'Немає що переглядати',
    'No objects to show': 'Немає що показати',
    'reviewed': 'переглянуто',
    'copy annotations': 'скопіювати анотації',
    'revert copy': 'скасувати копіювання',
    'clear annotations': 'очистити анотації',
    'mark all as reviewed': 'позначити все переглянутим',
    'expand visible techniques': 'розгорнути видимі техніки',
    'Skipped': 'Пропущено',
    'Back': 'Назад',
    'Done': 'Готово',
    'Finish': 'Завершити',

    # --- help ---
    'Documentation': 'Документація',
    'Table of Contents': 'Зміст',
    'Top ^': 'Угору ^',
}

ATTR = {
    'help': 'довідка',
    'close': 'закрити',
    'copy': 'копіювати',
    'add': 'додати',
    'remove': 'видалити',
    'search': 'пошук',
    'clear': 'очистити',
    'export': 'експорт',
    'legend': 'легенда',
    'comment': 'коментар',
    'link': 'посилання',
    'metadata': 'метадані',
    'filters': 'фільтри',
    'score': 'бал',
    'sorting': 'сортування',
    'settings': 'налаштування',
    'layer settings': 'налаштування шару',
    'color setup': 'кольори',
    'background color': 'колір тла',
    'toggle state': 'увімкнути / вимкнути',
    'search & multiselect': 'пошук і виділення',
    'selection behavior': 'поведінка виділення',
    'clear annotations on selected': 'очистити анотації виділених',
    'remove legend item': 'видалити пункт легенди',
    'render layer to SVG': 'зберегти шар як зображення SVG',
    'download SVG': 'зберегти SVG',
    'display settings': 'що показувати',
    'image size': 'розмір зображення',
    'toggle measurement unit': 'змінити одиниці виміру',
    'cell text is overflowing': 'текст не вміщається в клітинку',
    'pin/unpin tooltip': 'закріпити / відкріпити підказку',
    'unpin': 'відкріпити',
    'add a divider': 'додати розділювач',
    'remove divider': 'прибрати розділювач',
    'Name': 'Назва',
    'Description': 'Опис',
    'Version': 'Версія',
    'Domain': 'Фреймворк',
    'theme': 'тема',
    'font': 'шрифт',
    'Collection or STIX bundle URL': 'URL колекції чи STIX-набору',
    'Bundle version number': 'Номер версії набору',
    'Bundle domain': 'Фреймворк (домен) набору',
    'Domain identifier (e.g. defending-iaas)': 'Ідентифікатор домену (напр. defending-iaas)',
    'ATT&CK version (e.g. 12)': 'Версія даних (напр. 12)',
    'score expression': 'вираз для балів',
    'custom navigator url': 'URL налаштованого навігатора',
    'deselect all': 'зняти все виділення',
    'select all': 'виділити все',
    'Selection Controls': 'Виділення',
    'Layer Controls': 'Шар',
    'Technique Controls': 'Техніки',
}

# exact substrings, mostly string literals inside bindings
RAW = [
    ("'Hide Disabled' : 'Show Disabled'", "'Сховати вимкнені' : 'Показати вимкнені'"),
    ("['expand subtechniques', 'expand annotated subtechniques', 'collapse subtechniques']",
     "['розгорнути підтехніки', 'розгорнути підтехніки з анотаціями', 'згорнути підтехніки']"),
    ("'link' : 'cannot edit links on selected techniques with differing links'",
     "'посилання' : 'не можна редагувати посилання: у виділених технік вони різні'"),
    ("'metadata' : 'cannot edit metadata on selected techniques with differing metadata'",
     "'метадані' : 'не можна редагувати метадані: у виділених технік вони різні'"),
    ("'disable sticky toolbar' : 'enable sticky toolbar'",
     "'відкріпити панель інструментів' : 'закріпити панель інструментів'"),
    ("'no annotated techniques' : ''", "'немає технік з анотаціями' : ''"),
    ('[matTooltip]="\'mark all as reviewed\'"', '[matTooltip]="\'позначити все переглянутим\'"'),
    ('[matTooltip]="\'expand visible techniques\'"', '[matTooltip]="\'розгорнути видимі техніки\'"'),
    ("{{ filter[section] ? 'annotated' : '' }} techniques",
     "{{ filter[section] ? 'з анотаціями' : '' }}"),
    ("Reviewed {{ countReviewed(section) }}/{{ sectionLength(section) }} {{ filter[section] ? 'з анотаціями' : '' }}",
     "Переглянуто технік {{ filter[section] ? 'з анотаціями' : '' }}: {{ countReviewed(section) }}/{{ sectionLength(section) }}"),
    ("0 ? 'Next' : 'Skip' }}", "0 ? 'Далі' : 'Пропустити' }}"),
    ("0 ? 'another' : 'a' }} default layer", "0 ? 'ще один' : '' }} шар за замовчуванням"),
    ('{{ option }} layout', "{{ ({ side: 'збоку', flat: 'плоский', mini: 'мініатюра' })[option] || option }}"),
    ('&nbsp;techniques</ng-container>',
     '&nbsp;{{ techniquesWord(filterTechniques(tactic.techniques, tactic).length) }}</ng-container>'),
    ('{{ control | titlecase }}', '{{ control }}'),
    ('{{ stixType.label | titlecase }}', '{{ stixType.label }}'),
    ("{{ getControlDisplayName('", "{{ getControlDisplayName('"),
    ("') | titlecase }}", "') }}"),
    ('MITRE ATT&CK&reg; Navigator v{{ navVersion }}', 'DISARM Navigator v{{ navVersion }} — українською'),
]

ICON_OPEN = re.compile(r'<(mat-icon|span[^>]*class="[^"]*material-(icons|symbols-outlined)[^"]*")[^>]*>\s*$')


def norm(t):
    return ' '.join(t.split())


def translate(s, used):
    for a, b in RAW:
        if a in s:
            used.add(('RAW', a))
            s = s.replace(a, b)

    def attr(m):
        space, name, value = m.group(1), m.group(2), m.group(3).strip()
        if value in ATTR:
            used.add(('ATTR', value))
            return f'{space}{name}="{ATTR[value]}"'
        if value in TEXT:  # the same phrase is used both as text and as a tooltip
            used.add(('TEXT', value))
            return f'{space}{name}="{TEXT[value]}"'
        return m.group(0)
    s = re.sub(r'(\s)(matTooltip|placeholder|title|label|aria-label)="([^"]*)"', attr, s)

    out, pos = [], 0
    for m in re.finditer(r'>([^<>]+)<', s):
        inner = m.group(1)
        key = norm(inner)
        out.append(s[pos:m.start(1)])
        before = s[:m.start(0) + 1]
        last_tag = before[before.rfind('<'):]
        if key in TEXT and not ICON_OPEN.match(last_tag):
            used.add(('TEXT', key))
            lead = inner[:len(inner) - len(inner.lstrip())]
            trail = inner[len(inner.rstrip()):]
            out.append(lead + TEXT[key] + trail)
        else:
            out.append(inner)
        pos = m.end(1)
    out.append(s[pos:])
    return ''.join(out)


root = sys.argv[1]
used, changed = set(), []
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        n = translate(s, used)
        if n != s:
            open(p, 'w', encoding='utf-8').write(n)
            changed.append(os.path.relpath(p, root))
print('changed files:', len(changed))
for k in TEXT:
    if ('TEXT', k) not in used:
        print('unused TEXT:', k)
for k in ATTR:
    if ('ATTR', k) not in used:
        print('unused ATTR:', k)
for a, _ in RAW:
    if ('RAW', a) not in used:
        print('unused RAW:', a)
