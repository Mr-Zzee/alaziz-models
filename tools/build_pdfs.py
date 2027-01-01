# -*- coding: utf-8 -*-
"""Generate A4 print-ready PDFs (questions + answer key) for all 33 models."""
import json, os, subprocess, sys, html

TOOLS = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('ALAZIZ_OUT', '/workspace/new')

AR = json.load(open(os.path.join(TOOLS,'ar.json'), encoding='utf-8'))
DN = json.load(open(os.path.join(TOOLS,'dn.json'), encoding='utf-8'))
FONT = open(os.path.join(TOOLS,'font-400.b64'), encoding='utf-8').read().strip()

DIG = '٠١٢٣٤٥٦٧٨٩'
LETTERS = ['أ', 'ب', 'ج', 'د', 'هـ', 'و']


def ar(n):
    return ''.join(DIG[int(c)] if c.isdigit() else c for c in str(n))


def esc(s):
    return html.escape(str(s or ''), quote=False)


CSS = """
@font-face{font-family:Cairo;src:url(data:font/woff2;base64,__FONT__) format('woff2');font-weight:200 1000;font-style:normal}
@page{size:A4;margin:15mm 13mm 20mm;
  @bottom-center{content:"__FOOT__ — صفحة " counter(page, arabic-indic) " من " counter(pages, arabic-indic);
    font-family:Cairo,sans-serif;font-size:8pt;color:#666;border-top:.5pt solid #cfcfcf;padding-top:1.5mm;width:100%}}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:Cairo,'Segoe UI',Tahoma,sans-serif;font-size:10.5pt;line-height:1.9;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact;padding-bottom:7mm}
.hdr{border-bottom:2.5pt solid var(--navy);padding-bottom:3.5mm;margin-bottom:5mm}
.hdr .row{display:flex;justify-content:space-between;align-items:baseline;gap:6mm}
.brand{font-weight:900;font-size:13.5pt;color:var(--navy)}
.teacher{font-size:9pt;color:#555;font-weight:700}
h1{font-size:17pt;margin:3mm 0 2mm;font-weight:900;color:var(--navy)}
.meta{font-size:9pt;color:#444;font-weight:600}
.rule{height:1pt;background:#e2e2e2;margin:0 0 4mm}
.sec{background:var(--navy);color:#fff;font-size:11pt;font-weight:800;padding:1.6mm 4mm;border-radius:1.5mm;margin:6mm 0 4mm;break-after:avoid}
.passage{border:.8pt solid #dcdcdc;background:#faf8f3;border-radius:2mm;padding:3mm 4mm;margin:0 0 4.5mm;font-size:10pt;break-inside:avoid}
.plabel{font-weight:800;color:var(--accent);margin-bottom:1.2mm;font-size:9.5pt}
.q{display:flex;gap:3mm;margin:0 0 4.2mm;break-inside:avoid}
.qn{flex:none;width:7.2mm;height:7.2mm;border-radius:50%;background:var(--navy);color:#fff;font-weight:800;font-size:8.8pt;display:flex;align-items:center;justify-content:center;margin-top:1.2mm}
.qb{flex:1;min-width:0}
.stem{margin:0;font-weight:700}
.note{margin:1mm 0 0;font-size:9pt;color:#555}
.opts{list-style:none;margin:2mm 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1mm 7mm}
.opts li{font-size:10pt;font-weight:600}
.ol{font-weight:900;color:var(--accent);margin-inline-end:1.5mm}
.sub{margin:2.5mm 0 1mm;font-weight:800;font-size:10pt}
.copy{margin-top:1.5mm;border:.8pt dashed #c9c9c9;border-radius:2mm;padding:3mm 4mm;font-size:10.5pt;color:#222;background:#fcfcfc}
.key{break-before:page}
.keyhead{border-bottom:2.5pt solid var(--accent);padding-bottom:3mm;margin-bottom:5mm}
.keyhead h2{margin:0;font-size:16pt;font-weight:900;color:var(--navy)}
.keyhead p{margin:1.5mm 0 0;font-size:9pt;color:#555;font-weight:700}
.ak{display:flex;gap:3mm;margin:0 0 3.5mm;padding-bottom:2.5mm;border-bottom:.5pt solid #ececec;break-inside:avoid}
.ak .qn{background:var(--accent)}
.ans{font-weight:800}
.expl{font-size:9pt;color:#444;margin-top:.8mm;line-height:1.8}
.pts{margin:1.2mm 0 0;padding-inline-start:5mm;font-size:9pt;color:#333}
.pts li{margin-bottom:.5mm}
.tip{font-size:8.6pt;color:#6b7280;margin-top:.8mm}
"""

THEME = {
    'ar': {'navy': '#0E2140', 'accent': '#8C6D22', 'series': 'العزيز في اللغة العربية', 'subject': 'اللغة العربية', 'slug': 'arabic', 'label': 'عربي'},
    'dn': {'navy': '#0E2140', 'accent': '#0F5C4B', 'series': 'العزيز في التربية الدينية الإسلامية', 'subject': 'التربية الدينية الإسلامية', 'slug': 'islamic', 'label': 'دين'},
}


def q_block(q):
    out = ['<div class="q">', f'<span class="qn">{ar(q["n"])}</span>', '<div class="qb">']
    stem = esc(q.get('stem'))
    out.append(f'<p class="stem">{stem}</p>')
    if q.get('note'):
        out.append(f'<p class="note">{esc(q["note"])}</p>')
    if q.get('subtitle'):
        out.append(f'<div class="sub">{esc(q["subtitle"])}</div>')
    if q.get('copyline'):
        out.append(f'<div class="copy">{esc(q["copyline"])}</div>')
    opts = q.get('options') or []
    if opts:
        items = []
        for i, o in enumerate(opts):
            t = o.get('t') if isinstance(o, dict) else str(o)
            items.append(f'<li><span class="ol">{LETTERS[i]})</span>{esc(t)}</li>')
        out.append('<ul class="opts">' + ''.join(items) + '</ul>')
    out.append('</div></div>')
    return '\n'.join(out)


def a_block(q):
    out = ['<div class="ak">', f'<span class="qn">{ar(q["n"])}</span>', '<div class="qb">']
    typ = q.get('type')
    if typ == 'mcq':
        ci = q.get('correct', 0)
        opts = q.get('options') or []
        txt = ''
        if 0 <= ci < len(opts):
            o = opts[ci]
            txt = o.get('t') if isinstance(o, dict) else str(o)
        out.append(f'<div class="ans">الإجابة: ({LETTERS[ci]}) {esc(txt)}</div>')
        if q.get('why'):
            out.append(f'<div class="expl">{esc(q["why"])}</div>')
    elif typ == 'write':
        out.append('<div class="ans">سؤال تعبير حر — تُقيَّم الإجابة وفق معايير تصحيح التعبير المقررة.</div>')
    else:
        ans = q.get('answer') or ''
        if ans:
            out.append(f'<div class="ans">الإجابة النموذجية: <span style="font-weight:600">{esc(ans)}</span></div>')
        else:
            out.append('<div class="ans">إجابة مفتوحة.</div>')
        if q.get('why'):
            out.append(f'<div class="expl">{esc(q["why"])}</div>')
        pts = q.get('points') or []
        if pts:
            out.append('<ul class="pts">' + ''.join(f'<li>{esc(p)}</li>' for p in pts) + '</ul>')
    if q.get('hint'):
        out.append(f'<div class="tip">تلميح: {esc(q["hint"])}</div>')
    out.append('</div></div>')
    return '\n'.join(out)


def model_html(m, series, num):
    t = THEME[series]
    foot = "%s — إعداد وإشراف أ / عبدالعزيز سعيد — الصف الثالث الإعدادي" % t['series']
    css = ':root{--navy:%s;--accent:%s}\n' % (t['navy'], t['accent']) + CSS.replace('__FONT__', FONT).replace('__FOOT__', foot)
    qs = m['questions']
    passages = m.get('passages') or {}
    used = set()
    body = []
    cur_sec = None
    for q in qs:
        sec = q.get('section')
        if sec and sec != cur_sec:
            cur_sec = sec
            body.append(f'<h3 class="sec">{esc(sec)}</h3>')
        p = q.get('passage')
        if p and p not in used and p in passages:
            used.add(p)
            pv = passages[p]
            body.append('<div class="passage"><div class="plabel">%s</div><div>%s</div></div>'
                        % (esc(pv.get('label', '')), esc(pv.get('text', ''))))
        body.append(q_block(q))

    key = ['<div class="key">', '<div class="keyhead"><h2>نموذج الإجابة</h2>',
           '<p>%s — %s</p></div>' % (esc(m['title']), esc(t['subject']))]
    if m.get('answerNote'):
        key.append('<div class="passage" style="background:#fff8f0;border-color:#e8d3b0">%s</div>' % esc(m['answerNote']))
    cur_sec = None
    for q in qs:
        sec = q.get('section')
        if sec and sec != cur_sec:
            cur_sec = sec
            key.append(f'<h3 class="sec">{esc(sec)}</h3>')
        key.append(a_block(q))
    key.append('</div>')

    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{esc(m['title'])} — {esc(t['subject'])}</title>
<style>{css}</style></head><body>
<header class="hdr">
  <div class="row"><div class="brand">{esc(t['series'])}</div><div class="teacher">أ / عبدالعزيز سعيد</div></div>
  <h1>{esc(m['title'])}</h1>
  <div class="meta">{esc(t['subject'])} — الصف الثالث الإعدادي — الفصل الدراسي الأول <span dir="ltr">٢٠٢٦/٢٠٢٧</span> — الزمن: {esc(m.get('duration','٤٠ دقيقة'))} — عدد الأسئلة: {ar(len(qs))}</div>
</header>
{''.join(body)}
{''.join(key)}
</body></html>"""


def num_of(m, i):
    if 'num' in m:
        return int(m['num'])
    import re
    d = re.sub(r'\D', '', str(m.get('id', '')))
    return int(d) if d else i + 1


def main(only=None):
    outdir = os.path.join(OUT,'pdf')
    srcdir = os.environ.get('ALAZIZ_PDFSRC','/workspace/pdfsrc')
    os.makedirs(outdir, exist_ok=True)
    os.makedirs(srcdir, exist_ok=True)
    jobs = []
    for series, models in (('ar', AR), ('dn', DN)):
        for i, m in enumerate(models):
            n = num_of(m, i)
            jobs.append((series, m, n))
    made = []
    for series, m, n in jobs:
        slug = '%s-%02d' % (THEME[series]['slug'], n)
        if only and slug not in only:
            continue
        src = os.path.join(srcdir, slug + '.html')
        pdf = os.path.join(outdir, slug + '.pdf')
        open(src, 'w', encoding='utf-8').write(model_html(m, series, n))
        cmd = ['google-chrome', '--headless=new', '--disable-gpu', '--no-sandbox',
               '--no-pdf-header-footer', '--virtual-time-budget=8000',
               '--print-to-pdf=' + pdf, 'file://' + src]
        r = subprocess.run(cmd, capture_output=True, text=True)
        ok = os.path.exists(pdf) and os.path.getsize(pdf) > 3000
        made.append((slug, ok, os.path.getsize(pdf) if os.path.exists(pdf) else 0))
        if not ok:
            print('FAIL', slug, r.stderr[-400:])
    for slug, ok, size in made:
        print(slug, 'ok' if ok else 'FAIL', size)
    print('total', len(made), 'ok', sum(1 for _, o, _ in made if o))


if __name__ == '__main__':
    main(sys.argv[1:] or None)
