# -*- coding: utf-8 -*-
import json, re, html, os

TOOLS = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('ALAZIZ_OUT', '/workspace/new')

ar = json.load(open(os.path.join(TOOLS,'ar.json'), encoding='utf-8'))
dn = json.load(open(os.path.join(TOOLS,'dn.json'), encoding='utf-8'))

def num_of(m):
    if 'num' in m: return int(m['num'])
    return int(re.sub(r'\D', '', m['id']))

def preview_qs(m, limit=2):
    out = []
    for q in m['questions'][:limit]:
        item = {'n': q.get('n'), 'stem': q.get('stem', '')}
        if q.get('options'):
            item['options'] = [o.get('t', '') if isinstance(o, dict) else str(o) for o in q['options']]
        out.append(item)
    return out

cards = []
for m in sorted(ar, key=num_of):
    cards.append({'id': m['id'], 'num': num_of(m), 'title': m['title'], 'series': 'ar',
                  'subject': 'اللغة العربية', 'count': len(m['questions']),
                  'duration': m.get('duration', '٤٠ دقيقة'), 'qs': preview_qs(m)})
for m in sorted(dn, key=num_of):
    cards.append({'id': m['id'], 'num': num_of(m), 'title': m['title'], 'series': 'dn',
                  'subject': 'التربية الدينية الإسلامية', 'count': len(m['questions']),
                  'duration': m.get('duration', '٤٠ دقيقة'), 'qs': preview_qs(m)})

data_js = json.dumps(cards, ensure_ascii=False, separators=(',', ':'))
tpl = open(os.path.join(TOOLS,'new_template.html'), encoding='utf-8').read()
out = tpl.replace('/*__DATA__*/', data_js)
open(os.path.join(OUT,'index.html'), 'w', encoding='utf-8').write(out)
print('cards', len(cards), 'bytes', len(out.encode()))
