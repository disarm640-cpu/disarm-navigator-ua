"""Translate user-facing strings that live in TypeScript, config.json and index.html.

Every replacement must match exactly once (or already be applied), otherwise
the script stops: this protects against silently missing a string after an
upstream update.

Usage: python3 -I translate_code.py <nav-app/src>
"""
import os, sys

SRC = sys.argv[1]

EDITS = {
    'index.html': [
        ('<html lang="en">', '<html lang="uk">'),
    ],
    'app/app.component.ts': [
        ("title = 'ATT&CK® Navigator';", "title = 'DISARM Navigator — українською';"),
    ],
    'app/matrix/matrix-common.ts': [
        ('    public filterTechniques(techniques: Technique[], tactic: Tactic): Technique[] {',
         '    /** ua: Ukrainian plural for the technique counter under a column header */\n'
         '    public techniquesWord(n: number): string {\n'
         '        const d = n % 10, h = n % 100;\n'
         "        if (d === 1 && h !== 11) return 'техніка';\n"
         "        if (d >= 2 && d <= 4 && (h < 12 || h > 14)) return 'техніки';\n"
         "        return 'технік';\n"
         '    }\n\n'
         '    public filterTechniques(techniques: Technique[], tactic: Tactic): Technique[] {'),
    ],
    'app/tabs/tabs.component.html': [
        ('<h1><a href="http://attack.mitre.org">MITRE ATT&CK&reg; Navigator</a></h1>',
         '<h1><a href="https://disarmfoundation.github.io/disarm-navigator-mv/">DISARM Navigator</a></h1>\n'
         '                <p class="ua-note">Неофіційний український переклад. Фреймворк DISARM 2.0 (Observations і Assessments) '
         'перекладено українською, версії 1.6 і 1.7 лишилися англійською. Оригінальний навігатор: '
         '<a href="https://disarmfoundation.github.io/disarm-navigator-mv/">disarmfoundation.github.io/disarm-navigator-mv</a>. '
         'Створено на основі MITRE ATT&CK&reg; Navigator.</p>'),
    ],
    'app/tabs/tabs.component.ts': [
        ("alert('You must select a file to upload!');", "alert('Спершу виберіть файл для завантаження.');"),
    ],
    'app/tabs/tabs.component.ts#all': [
        ("'new tab'", "'нова вкладка'"),
        ("'new layer'", "'новий шар'"),
        ("this.getUniqueLayerName('layer')", "this.getUniqueLayerName('шар')"),
        ("this.getUniqueLayerName('layer by operation')", "this.getUniqueLayerName('шар з інших шарів')"),
    ],
    'app/search-and-multiselect/search-and-multiselect.component.ts': [
        ("label: 'Name',", "label: 'Назва',"),
        ("label: 'ATT&CK ID',", "label: 'ID',"),
        ("label: 'Description',", "label: 'Опис',"),
        ("label: 'Data Sources',", "label: 'Джерела даних',"),
        ("label: 'threat groups',", "label: 'групи загроз',"),
        ("label: 'software',", "label: 'програми',"),
        ("label: 'mitigations',", "label: 'контрзаходи',"),
        ("label: 'campaigns',", "label: 'кампанії',"),
        ("label: 'assets',", "label: 'активи',"),
        ("label: 'detection strategies',", "label: 'стратегії виявлення',"),
    ],
    'app/layer-settings/layer-settings.component.html': [
        ('                                    {{ option }}\n',
         "                                    {{ ({ average: 'середнє', min: 'мінімум', max: 'максимум', sum: 'сума' })[option] || option }}\n"),
    ],
    'app/svg-export/svg-export.component.ts': [
        ("let legendSection = { title: 'legend', contents: [] };", "let legendSection = { title: 'легенда', contents: [] };"),
        ("legendSection.contents.push({ label: 'gradient', data: self.buildGradient() });",
         "legendSection.contents.push({ label: 'градієнт', data: self.buildGradient() });"),
        ("legendSection.contents.push({ label: 'legend', data: self.buildLegend() });",
         "legendSection.contents.push({ label: 'легенда', data: self.buildLegend() });"),
        ("let aboutSection = { title: 'about', contents: [] };", "let aboutSection = { title: 'про шар', contents: [] };"),
        ("aboutSection.contents.push({ label: 'name', data: this.viewModel.name });",
         "aboutSection.contents.push({ label: 'назва', data: this.viewModel.name });"),
        ("aboutSection.contents.push({ label: 'description', data: this.viewModel.description });",
         "aboutSection.contents.push({ label: 'опис', data: this.viewModel.description });"),
        ("let domainSection = { title: 'domain', contents: [] };", "let domainSection = { title: 'фреймворк', contents: [] };"),
        ("domainSection.contents.push({ label: 'domain', data:", "domainSection.contents.push({ label: 'фреймворк', data:"),
        ("let platformSection = { title: 'platforms', contents: [] };", "let platformSection = { title: 'платформи', contents: [] };"),
        ("let filterData = { label: 'platforms', data:", "let filterData = { label: 'платформи', data:"),
        ("domainSection.title = 'domain & platforms';", "domainSection.title = 'фреймворк і платформи';"),
        ("let aggregateSection = { title: 'aggregate', contents: [] };", "let aggregateSection = { title: 'сукупний бал', contents: [] };"),
        ("label: 'function',", "label: 'функція',"),
        ("aggregateSection.contents.push({ label: 'unscored', data: 'includes unscored techniques as having a score of 0' });",
         "aggregateSection.contents.push({ label: 'без балу', data: 'техніки без балу рахуються як 0' });"),
    ],
    'app/layer-upgrade/layer-upgrade.component.ts': [
        ('''            .split(/[_-]+/)
            .map((s) => s.charAt(0).toUpperCase() + s.substring(1))
            .join(' ');''',
         '''            .split(/[_-]+/)
            .map((s) => s.charAt(0).toUpperCase() + s.substring(1))
            .join(' ')
            .replace(/^(.*)$/, (h) => (({
                Additions: 'Додані',
                Changes: 'Змінені',
                'Minor Changes': 'Дрібні зміни',
                Revocations: 'Замінені',
                Deprecations: 'Вилучені',
                Unchanged: 'Без змін',
                Finish: 'Завершення',
            }) as any)[h] || h);'''),
        ("\"The following techniques have been added to the dataset since the layer was created. You can review the techniques below to identify which may require annotations. Annotations may be added using the 'technique controls' in the toolbar.\"",
         "'Ці техніки додано до даних після створення шару. Перегляньте їх і вирішіть, яким потрібні анотації. Додати анотації можна кнопками групи «Техніки» на панелі інструментів.'"),
        ("'The following techniques have undergone major changes since the layer was created such as changes to scope or technique name. You can view the annotations you had previously added, map them to the current ATT&CK version, and adjust them as needed. You can also review the previous and current technique definitions by clicking the version numbers in each row.'",
         "'Ці техніки суттєво змінилися після створення шару (наприклад, змінилася назва чи зміст). Можна переглянути свої попередні анотації, перенести їх на поточну версію й виправити за потреби. Попереднє й поточне визначення техніки відкриваються кліком по номерах версій у рядку.'"),
        ("'The following techniques have had minor revisions since the layer was created such as typo corrections. The annotations have automatically been copied for these techniques, but you can review them if desired. You can also view the previous and current technique definitions by clicking the version numbers under the technique.'",
         "'Ці техніки дрібно змінилися після створення шару (наприклад, виправлено описки). Анотації до них скопійовано автоматично, але їх можна переглянути. Попереднє й поточне визначення відкриваються кліком по номерах версій під технікою.'"),
        ("'These are techniques which have been replaced by other techniques since the layer was created. You can view the replacing techniques and transfer annotations from the replaced techniques, adjusting them as nessecary. You can also review the replaced and replacing technique definitions by clicking the version numbers under the technique.'",
         "'Ці техніки після створення шару замінено іншими. Можна переглянути нові техніки й перенести на них анотації зі старих, за потреби виправивши. Визначення старої й нової техніки відкриваються кліком по номерах версій під технікою.'"),
        ("'These are techniques which have been removed from the dataset. You can view any annotations you had previously added to these techniques.'",
         "'Ці техніки вилучено з даних. Можна переглянути анотації, які ви до них додавали.'"),
        ("\"These are techniques which have not changed since the uploaded layer's ATT&CK version. The annotations have automatically been copied for these techniques, but you can review them if desired.\"",
         "'Ці техніки не змінилися від версії завантаженого шару. Анотації до них скопійовано автоматично, але їх можна переглянути.'"),
        ("\"The overview below indicates either the number of techniques you have reviewed in a section, if you have skipped a section, or if there are no techniques to review in that section. Annotations mapped to the current version have been saved to the new layer.\\n\\nVerify your changes and click 'Done' to complete the layer upgrade workflow. Once completed you cannot return to this workflow.\"",
         "'Нижче для кожного розділу показано, скільки технік ви переглянули, чи розділ пропущено, чи в ньому нічого переглядати. Анотації, перенесені на поточну версію, збережено в новому шарі.\\n\\nПеревірте зміни й натисніть «Готово», щоб завершити оновлення шару. Після цього повернутися до майстра не вийде.'"),
    ],
    'app/classes/stix/stix-object.ts': [
        ('    public readonly name: string; // name of object\n',
         '    public readonly name: string; // name of object\n'
         '    public readonly sortName: string; // ua: original English name, used for sorting so the order matches the original navigator\n'),
        ('        this.name = stixSDO.name;\n',
         '        this.name = stixSDO.name;\n'
         '        this.sortName = stixSDO.x_disarm_name_en || stixSDO.name;\n'),
    ],
    'app/classes/view-model.ts#all': [
        ('technique1.name.localeCompare(technique2.name)', 'technique1.sortName.localeCompare(technique2.sortName)'),
        ('technique2.name.localeCompare(technique1.name)', 'technique2.sortName.localeCompare(technique1.sortName)'),
    ],
    'assets/config.json': [
        ('"display_name": "search & multiselect"', '"display_name": "пошук і виділення"'),
        ('"display_name": "deselect techniques"', '"display_name": "зняти виділення"'),
        ('"display_name": "selection behavior"', '"display_name": "поведінка виділення"'),
        ('"display_name": "layer settings"', '"display_name": "налаштування шару"'),
        ('"display_name": "export"', '"display_name": "експорт"'),
        ('"display_name": "filters"', '"display_name": "фільтри"'),
        ('"display_name": "sorting"', '"display_name": "сортування"'),
        ('"display_name": "color setup"', '"display_name": "кольори"'),
        ('"display_name": "show/hide disabled"', '"display_name": "показати / сховати вимкнені"'),
        ('"display_name": "sub-techniques"', '"display_name": "підтехніки"'),
        ('"display_name": "toggle state"', '"display_name": "увімкнути / вимкнути"'),
        ('"display_name": "background color"', '"display_name": "колір тла"'),
        ('"display_name": "scoring"', '"display_name": "бал"'),
        ('"display_name": "comment"', '"display_name": "коментар"'),
        ('"display_name": "link"', '"display_name": "посилання"'),
        ('"display_name": "metadata"', '"display_name": "метадані"'),
        ('"display_name": "clear annotations on selected"', '"display_name": "очистити анотації виділених"'),
    ],
}

errors = 0
for rel, pairs in EDITS.items():
    every = rel.endswith('#all')
    rel = rel.split('#')[0]
    p = os.path.join(SRC, rel)
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        if every:
            s = s.replace(old, new)
            continue
        if new in s:
            continue  # already applied (new text may itself contain the old one)
        if s.count(old) != 1:
            print(f'NOT FOUND exactly once ({s.count(old)}): {rel}: {old[:70]}')
            errors += 1
            continue
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
print('errors:', errors)
sys.exit(1 if errors else 0)
