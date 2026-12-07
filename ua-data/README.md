# DISARM Navigator українською

Неофіційний український переклад навігатора
[DISARM Navigator](https://disarmfoundation.github.io/disarm-navigator-mv/)
(форк [DISARMFoundation/disarm-navigator-mv](https://github.com/DISARMFoundation/disarm-navigator-mv),
який сам є форком MITRE ATT&CK® Navigator).

## Що перекладено

- **Дані DISARM 2.0:** Observations (385 технік, 15 категорій) і Assessments (182 оцінки, 7 категорій).
  Перекладено назви й описи. Наприкінці кожного опису додано англійський оригінал, тож пошук знаходить і англійські слова.
- **Інтерфейс:** кнопки, підказки, меню, налаштування шару, експорт у SVG.
- **Без змін:** DISARM v1.6 і v1.7 (англійською, як в оригіналі) та сторінка довідки.

Порядок технік у колонках такий самий, як в оригіналі. Навігатор сортує техніки за алфавітом за назвою, тож з українськими назвами порядок змінився б. Тому `build_ua_stix.py` зберігає англійську назву в полі `x_disarm_name_en`, а навігатор сортує за нею (`sortName` у `classes/stix/stix-object.ts` і `classes/view-model.ts`).

Шари сумісні з оригінальним навігатором. Ідентифікатори доменів (`disarm-v2.0-observations`,
`disarm-v2.0-assessments`) лишилися такими самими, тож шар, збережений тут, відкривається в оригіналі, і навпаки.

## Файли

| Файл | Що робить |
|---|---|
| `ua-data/obs_p05.json`, `obs_p06.json`, `obs_p07.json`, `ass_all.json` | переклади технік: `ID → [назва, опис, примітка]` |
| `ua-data/categories_ua.json` | переклади категорій (TA21…TA92) |
| `ua-data/build_ua_stix.py` | бере офіційний англійський STIX і підставляє переклади |
| `ua-data/translate_ui.py` | перекладає шаблони інтерфейсу (`*.html`) |
| `ua-data/translate_code.py` | перекладає рядки в TypeScript, `config.json`, `index.html` |
| `nav-app/src/assets/data/*.json` | готові українські STIX-набори, які відкриває навігатор |
| `nav-app/src/assets/index.json` | список колекцій: v2.0 веде на українські файли |

## Як оновити переклад, коли DISARM випустить нові дані

```bash
curl -sSfL -o /tmp/obs.json https://raw.githubusercontent.com/DISARMFoundation/disarm-stix-20-observable/refs/heads/main/output/DISARM.json
curl -sSfL -o /tmp/ass.json https://raw.githubusercontent.com/DISARMFoundation/DISARMframeworks-20-assessments/refs/heads/main/CODE/DISARM-STIX2/output/DISARM.json
python3 -I ua-data/build_ua_stix.py /tmp/obs.json obs nav-app/src/assets/data/disarm-v2-observations-ua.json
python3 -I ua-data/build_ua_stix.py /tmp/ass.json ass nav-app/src/assets/data/disarm-v2-assessments-ua.json
```

Якщо з'явилися нові техніки, скрипт виведе `missing [...]`. Їх треба додати в `ua-data/*.json` і запустити скрипт ще раз.

## Локальна збірка

```bash
cd nav-app
npm ci
npx ng build --configuration production --aot=false --base-href=/disarm-navigator-ua/
```

Сайт публікує на GitHub Pages workflow `.github/workflows/github-pages.yml` після кожного push у `master`.
Шлях `--base-href` у ньому має збігатися з назвою репозиторію.

Ліцензії: код — Apache 2.0 (`LICENSE.txt`, `NOTICE.txt`), дані DISARM — CC BY-SA 4.0 (DISARM Foundation).
