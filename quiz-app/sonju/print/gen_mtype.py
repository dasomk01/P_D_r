# M형(모두 고르기) 모음 PDF: 정태오 기출 + 변형(rx) + 다른 교수님 M형 기출·변형 포인트
# 사용: python3 print/gen_mtype.py  (sonju 폴더에서) → print/M형_모두고르기.html / .pdf
import json, re, os, sys, base64, html, importlib.util, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
SCR = sys.argv[1] if len(sys.argv) > 1 else ''
items = {}
h = open('sonju-app.html').read(); dec = json.JSONDecoder()
for m in re.finditer(r'\{"k":"sj-', h):
    try: o, _ = dec.raw_decode(h[m.start():]); items[o['k'][3:]] = o
    except Exception: pass

def load(f):
    s = importlib.util.spec_from_file_location('m', f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
IMGK = {}
for f in ['yimg_acls.py', 'yimg_abd.py']:
    m = load(f); IMGK.update(m.IMG)

CIR = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮'
TAGS = [r'🎓\s*올해 수업', r'📚\s*학습지에만\(올해 수업엔 없음\)', r'🧠\s*수업 외 지식\([^)]*\)', r'🎓올해']
EMO = re.compile('[\U0001F000-\U0001FFFF☀-➿⭐️‍]')
def clean(t):
    for p in TAGS: t = re.sub(p, '', t)
    return EMO.sub('', t).strip()
def e(t): return html.escape(clean(t)).replace('\n', '<br>')

def img_tag(k):
    v = IMGK.get(k)
    if not v: return ''
    p = v[0] if isinstance(v, list) else 'img/acls-%s.jpg' % v
    if not os.path.exists(p): return ''
    b = base64.b64encode(open(p, 'rb').read()).decode()
    return '<img class="fig" src="data:image/jpeg;base64,%s">' % b

def cols(ch):
    L = max(len(c) for c in ch)
    return 3 if L <= 24 else 2 if L <= 46 else 1

def chgrid(ch, ans=None):
    n = cols(ch)
    return '<div class="ch c%d">%s</div>' % (n, ''.join('<div><b>%s</b> %s</div>' % (CIR[i], e(c)) for i, c in enumerate(ch)))

def anss(ans): return ''.join(CIR[a - 1] for a in sorted(ans))

def expl(ch, exps, ans, full=True):
    out = []
    for i, x in enumerate(exps):
        x = clean(x)
        if not full and re.fullmatch(r'(정답|오답)\.?', x): continue
        if not x: continue
        cls = 'ok' if (i + 1) in ans else 'xx'
        out.append('<span class="%s"><b>%s</b> %s</span>' % (cls, CIR[i], html.escape(x)))
    return '<div class="ex">%s</div>' % ' '.join(out) if out else ''

def basis_short(b, n=420):
    b = clean(b)
    b = re.split(r'학습지 해설 요약', b)[0]
    b = b.replace('올해 수업 기준:', '').strip(' :')
    return html.escape(b[:n] + ('…' if len(b) > n else ''))

Q = [0]
def qno():
    Q[0] += 1; return Q[0]

def card(tag, stem, ch, ans, basis, exps, k=None, full=True, note=''):
    n = qno()
    s = '<div class="q"><div class="qh"><span class="no">%d</span> <span class="tag">%s</span></div>' % (n, html.escape(tag))
    s += '<div class="st">%s</div>' % e(stem)
    if k: s += img_tag(k)
    if ch: s += chgrid(ch)
    s += '<div class="ans"><div class="al">정답 %s</div>' % anss(ans)
    if basis: s += '<div class="bs">%s</div>' % basis
    if note: s += '<div class="bs">%s</div>' % note
    if exps: s += expl(ch, exps, ans, full)
    s += '</div></div>'
    return s

out = []
# ---------- 1. 정태오 M형 기출 ----------
out.append('<h2>1. 정태오 M형·R형 기출 <small>(모두 고르기 · N가지)</small></h2>')
J = [('y-acls-vf10c-2016', '2016 R38'), ('y-acls-vf10d-2016', '2016 R39'), ('y-acls-asys-2019', '2019 주1'),
     ('y-acls-vfcommon-2019', '2019 주2'), ('y-acls-vf10b-2018', '2018 객35'), ('y-acls-vf45-2014', '2014 객28'),
     ('y-acls-pea-2014', '2014 객29'), ('y-acls-tdpcase-2013-객25', '2013 객25')]
VB = {'y-acls-vf10c-2016': 'VF 지속 10분 = shock → CPR 2분 → shock + epinephrine 1 mg(3–5분마다) → shock + amiodarone 300 mg(다음 150 mg). 그동안 가슴압박·모니터·산소 계속, 제세동은 비동기 200 J(이상성). 동기화·100 J·atropine·adenosine·verapamil 오답(정태오 강의록 p.86–87, STT 약 37:51–40:39).',
      'y-acls-vf10d-2016': '10분 동안 쓴 약 = epinephrine + amiodarone. Mg는 TdP용, atropine은 arrest 알고리즘에서 빠짐, adenosine·verapamil은 SVT용(정태오 강의록 p.86–87, STT 약 40:39).'}
for k, y in J:
    o = items[k]
    note = ''
    if k == 'y-acls-vf10c-2016' or k == 'y-acls-vf10d-2016':
        note = '⑫ vasopressin: 2016 학습지 정답엔 있었지만 AHA 2015부터 심정지 알고리즘에서 빠짐 · 정태오 STT 약 40:39 「지금은 거의 안 씁니다」 → 올해 기준 오답'
    if o['fl'].get('rd'): note = (note + ' · ' if note else '') + '정답보기 카드(채점 제외)'
    imgk = k if not k.endswith('vf10d-2016') else None
    bs = basis_short(o['basis'])
    if k in VB: bs = VB[k]
    out.append(card('기출 ' + y, o['stem'], o['choices'], o['ans'], bs, o['exps'], imgk, True, note))

# ---------- 2. 정태오 변형 ----------
out.append('<h2 class="pb">2. 정태오 변형 문제 <small>(앱 「[R형 변형]」 티야 52장 · 같은 선지 목록 쓰는 문제는 묶음)</small></h2>')
TITLE = {'rx-a-01': 'ACLS – 심정지 공통 선지 (VF·무수축·PEA·ROSC)', 'rx-a-09': 'ACLS – 2019 주1·주2 공통 선지형',
         'rx-a-13': 'ACLS – 맥박 있는 빈맥·서맥 공통 선지', 'rx-a-21': 'ACLS – 문장형',
         'rx-s-01': '쇼크 – 치료 공통 선지', 'rx-s-05': '쇼크 – 폐쇄성 쇼크 공통 선지', 'rx-s-08': '쇼크 – 약물 공통 선지',
         'rx-s-10': '쇼크 – 번들·목표치', 'rx-s-12': '쇼크 – 신체 소견 공통 선지',
         'rx-s-16': '환경 – 저체온·동상 공통 선지', 'rx-s-19': '환경 – 열 손상 공통 선지', 'rx-s-21': '환경 – 뱀 교상 공통 선지',
         'rx-s-23': '환경 – 전기·낙뢰·벌 공통 선지'}
for f in ['tq_rx_acls.py', 'tq_rx_shock.py']:
    m = load(f)
    for mod, L in m.TQ.items():
        groups = collections.OrderedDict()
        for t in L: groups.setdefault(tuple(t[3]), []).append(t)
        for ch, ts in groups.items():
            k0 = ts[0][1]
            if k0 in TITLE: out.append('<h3>%s</h3>' % TITLE[k0])
            if len(ts) == 1:
                _, k, stem, ch, ans, basis, exps, src, notes = ts[0]
                out.append(card('변형', stem, list(ch), ans, html.escape(clean(basis)), exps, None, False))
                continue
            out.append('<div class="common"><div class="cl">공통 선지 (아래 %d문제)</div>%s</div>' % (len(ts), chgrid(list(ch))))
            for _, k, stem, ch2, ans, basis, exps, src, notes in ts:
                n = qno()
                s = '<div class="q"><div class="qh"><span class="no">%d</span> <span class="tag">변형 · 공통 선지</span></div>' % n
                s += '<div class="st">%s</div>' % e(stem)
                s += '<div class="ans"><div class="al">정답 %s</div><div class="bs">%s</div>%s</div></div>' % (
                    anss(ans), html.escape(clean(basis)), expl(list(ch2), exps, ans, False))
                out.append(s)

# ---------- 3. 다른 교수님 ----------
out.append('<h2 class="pb">3. 다른 교수님 <small>(M형 기출 + 변형 포인트)</small></h2>')
O = [('y-airway-etproc-2025', '두아람 2025 객41'), ('y-airway-etadv-2025', '두아람 2025 객42'),
     ('y-mon-hypo-2025', '두아람 2025 객48'), ('y-abd2-nom-2021', '유희철 2021 객17 (2가지)')]
out.append('<h3>M형 기출 (올해 담당 교수님 출제)</h3>')
for k, y in O:
    o = items[k]
    out.append(card('기출 ' + y, o['stem'], o['choices'], o['ans'], basis_short(o['basis'], 300), o['exps'], k, True))
vp = os.path.join(SCR, 'vpoints.json') if SCR else ''
if vp and os.path.exists(vp):
    out.append('<h3>교수님별 변형 포인트 <small>(모두 고르기로 바뀌기 쉬운 목록 – 교수님 발언·강의록 기준)</small></h3>')
    for P in json.load(open(vp)):
        s = '<div class="vp"><div class="vph">%s <small>%s</small></div><ul>' % (html.escape(P['prof']), html.escape(P.get('topic', '')))
        for p in P['points']:
            s += '<li>%s' % html.escape(clean(p['t']))
            if p.get('trap'): s += ' <span class="trap">함정: %s</span>' % html.escape(clean(p['trap']))
            s += ' <span class="src">%s</span></li>' % html.escape(clean(p.get('src', '')))
        out.append(s + '</ul></div>')

CSS = '''
@page{size:A4;margin:11mm 10mm 12mm}
*{box-sizing:border-box}
body{font-family:"WenQuanYi Zen Hei",sans-serif;font-size:8.6pt;line-height:1.38;color:#111;margin:0}
h1{font-size:15pt;margin:0 0 2px}
.sub{color:#555;font-size:8pt;margin-bottom:6px}
h2{font-size:11.5pt;border-bottom:2px solid #222;padding-bottom:2px;margin:8px 0 5px}
h2 small,h3 small{font-weight:normal;color:#666;font-size:8pt}
h3{font-size:9.8pt;margin:8px 0 3px;color:#1b4b8a;break-after:avoid}
.pb{break-before:page}
.q{border:1px solid #bbb;border-radius:4px;padding:4px 6px;margin:0 0 5px;break-inside:avoid}
.qh{font-size:7.6pt;color:#555;margin-bottom:1px}
.no{display:inline-block;background:#222;color:#fff;border-radius:3px;padding:0 5px;font-weight:bold}
.tag{color:#444}
.st{font-weight:bold;margin-bottom:2px}
.ch{display:grid;gap:0 10px;margin:2px 0 3px}
.c3{grid-template-columns:1fr 1fr 1fr}.c2{grid-template-columns:1fr 1fr}.c1{grid-template-columns:1fr}
.common{background:#eef3fa;border:1px solid #9db3d3;border-radius:4px;padding:4px 6px;margin:2px 0 5px;break-inside:avoid}
.cl{font-weight:bold;color:#1b4b8a;font-size:8pt}
.ans{border-top:1px dashed #aaa;margin-top:2px;padding-top:2px;font-size:7.9pt}
.al{font-weight:bold;color:#b00020}
.bs{color:#222}
.ex{color:#333;margin-top:1px}
.ex span{margin-right:5px}
.ex .ok b{color:#b00020}.ex .xx b{color:#666}
.fig{max-width:62%;max-height:120px;display:block;margin:2px 0}
.vp{margin:0 0 5px;break-inside:avoid}
.vph{font-weight:bold;font-size:9pt;border-left:3px solid #1b4b8a;padding-left:4px}
.vp ul{margin:2px 0 0 0;padding-left:16px}
.vp li{margin:0}
.trap{color:#a35200}
.src{color:#777;font-size:7.3pt}
'''
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>' % CSS
doc += '<h1>손주술 M형(모두 고르기) 모음</h1><div class="sub">정태오 기출 M·R형 → 정태오 변형 52문제 → 다른 교수님 M형 기출·변형 포인트 · 문제 바로 밑에 정답·해설 · 2026-12-09 앱 v86 기준</div>'
doc += '\n'.join(out) + '</body></html>'
open('print/M형_모두고르기.html', 'w').write(doc)
print('questions', Q[0])
