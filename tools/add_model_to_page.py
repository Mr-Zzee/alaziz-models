# -*- coding: utf-8 -*-
"""أضف نموذجًا جديدًا إلى بيانات صفحة النماذج (arabic.html / religion.html).

الصفحتان مبنيتان من ملف واحد: بيانات النماذج جوّاهما.
- arabic.html : مصفوفة مبنية من متغيرات جافاسكريبت ثم `.sort((e,t)=>Number(e.id.split(...`
- religion.html: مصفوفة JSON عادية تبدأ بـ `var te=[{"id":"din-01"`

السكربت بيقرأ النموذج من tools/ar.json أو tools/dn.json (بالـ id) ويحقنه في نسخة من الصفحة.

الاستخدام:
    python3 tools/add_model_to_page.py --series ar --id model-19 \
        --page /workspace/alaziz-models/arabic.html --out /workspace/new/arabic.html

لو حبيت تحقن نموذجًا من ملف JSON مستقل:
    python3 tools/add_model_to_page.py --model-file /tmp/model19.json --page ... --out ...
"""
import argparse
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))

AR_MARKER = '].sort((e,t)=>Number(e.id.split('
DN_ARRAY_RE = re.compile(r'var\s+te=\[\{')


def load_model(series, model_id, model_file):
    if model_file:
        with open(model_file, encoding='utf-8') as fh:
            return json.load(fh)
    with open(os.path.join(TOOLS, '%s.json' % series), encoding='utf-8') as fh:
        models = json.load(fh)
    for m in models:
        if m.get('id') == model_id:
            return m
    raise SystemExit('مفيش نموذج بالـ id ده في %s.json: %s' % (series, model_id))


def inject(html, model):
    mid = model['id']
    if ('"id":"%s"' % mid) in html or ('id:`%s`' % mid) in html:
        raise SystemExit('النموذج %s موجود في الصفحة بالفعل' % mid)

    blob = json.dumps(model, ensure_ascii=False, separators=(',', ':'))

    i = html.find(AR_MARKER)
    if i != -1:                                   # صفحة العربي: مصفوفة متغيرات
        return html[:i] + ',' + blob + html[i:]

    m = DN_ARRAY_RE.search(html)                  # صفحة الدين: مصفوفة JSON
    if not m:
        raise SystemExit('مش لاقي مصفوفة النماذج في الصفحة — اتأكد إن الملف هو الصفحة الأصلية')
    start = html.index('[', m.start())
    _, end = json.JSONDecoder().raw_decode(html[start:])
    pos = start + end - 1                         # مكان قوس الإغلاق ]
    return html[:pos] + ',' + blob + html[pos:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--series', choices=['ar', 'dn'])
    ap.add_argument('--id', dest='model_id')
    ap.add_argument('--model-file')
    ap.add_argument('--page', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    if not a.model_file and not a.model_id:
        raise SystemExit('محتاج --id أو --model-file')

    model = load_model(a.series, a.model_id, a.model_file)
    html = open(a.page, encoding='utf-8').read()
    out = inject(html, model)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('حقنت %s في %s (%d → %d حرف)' % (model['id'], a.out, len(html), len(out)))


if __name__ == '__main__':
    main()
