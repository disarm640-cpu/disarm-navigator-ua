"""Build Ukrainian copies of the DISARM 2.0 STIX bundles for the Navigator.

Takes the official English bundle and replaces, by DISARM ID:
  * technique names/descriptions  <- ua-data/obs_*.json, ass_all.json  ([name, description, note])
  * category (tactic) names/descriptions <- ua-data/categories_ua.json
  * matrix name/description
The English name and description are kept at the end of each description,
so search in the Navigator also finds English words.

Usage: python3 -I build_ua_stix.py <en_bundle.json> <obs|ass> <out.json>
"""
import json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
src, kind, out = sys.argv[1], sys.argv[2], sys.argv[3]

ua = {}
for f in ('obs_p05.json', 'obs_p06.json', 'obs_p07.json', 'ass_all.json'):
    with open(os.path.join(here, f), encoding='utf-8') as fh:
        ua.update(json.load(fh))
with open(os.path.join(here, 'categories_ua.json'), encoding='utf-8') as fh:
    cats = json.load(fh)

MATRIX = {
    'obs': ('DISARM 2.0 — Observations (спостереження)',
            'Фреймворк спостережень DISARM 2.0 стандартизує опис того, що аналітик бачить у джерелах '
            'під час ймовірної операції чи кампанії впливу: хто діяв, що зробив і з яким матеріалом.'),
    'ass': ('DISARM 2.0 — Assessments (оцінки)',
            'Фреймворк оцінок DISARM 2.0 стандартизує висновки аналітика щодо ймовірної операції чи '
            'кампанії впливу: її вплив, застосовані техніки, вразливості й актора.'),
}

with open(src, encoding='utf-8') as fh:
    bundle = json.load(fh)


def ext_id(o):
    for r in o.get('external_references', []):
        if r.get('external_id'):
            return r['external_id']
    return None


def with_original(uk_desc, en_name, en_desc):
    tail = 'Оригінал (англ.): ' + en_name
    if en_desc:
        tail += ' — ' + en_desc
    return (uk_desc + '\n\n' + tail) if uk_desc else tail


missing, done = [], 0
for o in bundle['objects']:
    t = o.get('type')
    if t == 'attack-pattern':
        i = ext_id(o)
        if i not in ua:
            missing.append(i)
            continue
        name, desc = ua[i][0], ua[i][1]
        o['description'] = with_original(desc, o['name'], o.get('description', ''))
        o['x_disarm_name_en'] = o['name']  # the navigator sorts by this, so the order matches the original
        o['name'] = name
        done += 1
    elif t == 'x-mitre-tactic':
        i = ext_id(o)
        if i not in cats:
            missing.append(i)
            continue
        o['description'] = with_original(cats[i][1], o['name'], o.get('description', ''))
        o['name'] = cats[i][0]
        done += 1
    elif t == 'x-mitre-matrix':
        o['name'], o['description'] = MATRIX[kind]

with open(out, 'w', encoding='utf-8') as fh:
    json.dump(bundle, fh, ensure_ascii=False, indent=1)
print(f'{kind}: translated {done} objects, missing {len(missing)} {missing[:10]} -> {out}')
if missing:
    sys.exit(1)
