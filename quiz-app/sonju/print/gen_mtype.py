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
TAGS = [r'🎓\s*올해 수업', r'🎓올해']
REP = [(r'📚\s*학습지에만\(올해 수업엔 없음\)', ' [올해 수업엔 없음]'), (r'🧠\s*수업 외 지식\([^)]*\)', ' [수업 외 지식]'), ('🔎', '[올해 기준] ')]
EMO = re.compile('[\U0001F000-\U0001FFFF☀-➿⭐️‍]')
def clean(t):
    for p in TAGS: t = re.sub(p, '', t)
    for a, b in REP: t = re.sub(a, b, t)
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
    if not ch: return ''
    n = cols(ch)
    return '<div class="ch c%d">%s</div>' % (n, ''.join('<div><b>%s</b> %s</div>' % (CIR[i], e(c)) for i, c in enumerate(ch)))

def anss(ans): return ''.join(CIR[a - 1] for a in sorted(ans)) if ans else '(주관식 – 위 「올해 vs 원형」 상자의 모범답)'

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

CH = {
 'y-acls-vf10c-2016': ('①②③⑤⑧⑫⑬', '①②③⑤⑧⑬', ['⑫ vasopressin 빠짐 – AHA 2015부터 심정지 알고리즘에서 삭제(epinephrine보다 이득 없음), 정태오 STT 약 40:39 「지금은 거의 안 씁니다」. 강의록 p.86–87 슬라이드엔 옛 알고리즘이라 아직 남아 있음', '⑧ amiodarone 200 mg은 복원 용량 – 올해 기준 300 mg, 다음 150 mg', '제세동 = 비동기 200 J(이상성). 동기화(⑪)·100 J(④)는 여전히 오답']),
 'y-acls-vf10d-2016': ('⑤⑧⑫', '⑤⑧', ['⑫ vasopressin 빠짐(위와 같은 이유) → 10분 동안 쓴 약은 epinephrine + amiodarone만']),
 'y-acls-asys-2019': (None, None, ['답 그대로 – 무수축은 shock 없음, CPR + epinephrine 1 mg 3–5분마다(강의록 p.86–87)', '맥박 확인 반복은 압박 중단만 늘려 여전히 오답']),
 'y-acls-vfcommon-2019': (None, None, ['답 그대로 ①③⑤⑦', '⑤ amiodarone 용량은 복원상 숫자 – 올해 기준 300 mg(다음 150 mg)']),
 'y-acls-vf10b-2018': (None, None, ['답 그대로 ⑤⑧(epinephrine + amiodarone)', 'vasopressin은 올해 기준 안 씀(STT 약 40:39)']),
 'y-acls-vf45-2014': (None, None, ['답 그대로 ②⑦', '압박 속도: 당시 「분당 100회」 → 지금은 100–120회(STT 약 03:57·04:54). 100회도 범위 안이라 정답', '④ vasopressin: 당시 「epinephrine 대체 가능」 → 지금은 거의 안 씀']),
 'y-acls-pea-2014': (None, None, ['답 그대로 ②③', '전문기도 후 환기: 지금은 6초마다 1회(분당 10회) → ① 「10–12회」는 여전히 오답', '④ vasopressin·⑤ atropine은 지금 심정지 알고리즘에서 빠짐']),
 'y-acls-tdpcase-2013-객25': (None, None, ['답 그대로 ④⑤ – 다만 이경석 교수님 문제(2013)이고 올해 수업엔 TCA 심독성(윤재철 12/3 중독 STT 40:33)만 있음 → 앱에선 정답보기 카드', 'TdP 치료 Mg은 정태오 강의록 p.117과 같음']),
 'y-airway-etproc-2025': (None, None, ['답 그대로 ④(a,b,c,e) – 올해 강의록 p.49–51 그대로', '함정 d: 튜브 끝은 carina 「위」(커프 근위부가 성대 2–3 cm 아래, 성인 21–23 cm)']),
 'y-airway-etadv-2025': (None, None, ['답 그대로 ⑤(a,b,c,d) – 강의록 p.32–33 별표', '삽관 후엔 30:2 안 지키고 압박 중단 없이 분당 8–10회(강의록 p.33)']),
 'y-mon-hypo-2025': (None, None, ['답 그대로 ⑤ – 강의록 p.57 ★ 「잘 외워」, STT 4교시 약 32:33 「외우세요. 다 외우세요. 4가지 다」']),
 'y-chest-dia-2025': (None, None, ['답 그대로 ③(a,b,c) – 강의록 p.34 「7. Diaphragm」, STT 4교시 약 14:00–15:15', '왼쪽 > 오른쪽(간이 완충), 왼쪽은 장 탈장·감돈 → urgent, 오른쪽은 urgent or elective', '함정 d: 단독 손상보다 다발성 복합손상(특히 복부)이 흔함 – 2023 객35 선지 그대로 2025에 다시 냄']),
 'y-chest-rib-2025': (None, None, ['답 그대로 ⑤(a,b,c,d 전부) – 강의록 p.12–13, STT 3교시 약 26:04–31:11', '9번 아래 늑골 → 비장·간·신장(CT), uncomplicated → 보존적 치료, bone scan이 가장 정확(routine 아님, 약 31:11), 단순 늑골 골절 통증 평균 50일 넘게']),
 'y-abd2-prim-2025': (None, None, ['답 그대로 ①(a,c) – 유희철 강의록 p.8 ABCDE·p.26 초음파 검사자 숙련도·p.27 「CT should not be performed in unstable patients」, STT 약 14:53', '함정 b: 불안정하면 CT 아님(FAST) / d: 심부전·신부전 과거력 = 고위험군 → 외래추시 안 됨', '2023 같은 문제도 정답 ①']),
 'y-acls-vf10a-2018': (None, None, ['답 그대로 ⑥ 비동기 200 J – VF는 QRS를 못 잡아 동기화 불가(강의록 p.28), 이상성 120–200 J(p.87)', '같은 공통 보기 8개로 객35(10분 동안 쓴 약 = ⑤⑧)도 냄 – 정태오식 「공통 보기 여러 문제」']),
 'y-acls-hqcpr-2021': (None, None, ['모범답: ① 분당 100–120회 ② 깊이 5–6 cm ③ 매번 완전한 이완(full recoil) ④ 압박 중단 최소화 ⑤ 과환기 피하기', '올해 기준: 속도·깊이 숫자 그대로(STT 약 03:57·04:54, 강의록 p.10–11). 2018 주36은 다른 교수님 출제, 2020·2021은 정태오']),
 'fh-p04': (None, None, ['형성평가 = 올해 두아람 교수님 문제(원형 없음). 2025 객41과 같은 내용 – 함정 ⓓ carina 「아래」 → 위가 맞음']),
 'fh-p05': (None, None, ['형성평가 = 올해 김태윤 교수님 문제. 2025 객6·2023 객35와 같은 내용, 정답 a,b,c – 함정 d(단독 손상이 더 흔하다 ×)']),
 'fh-yj-22': (None, None, ['형성평가 = 올해 윤재철 교수님 슬라이드 문제(정답만 있고 선지는 앱에서 강의록으로 만듦)', '화재 + CO 정상 + 산증 → 시안화물: hydroxocobalamin + sodium thiosulfate, nitrite는 메트헤모글로빈 만들어 화재 현장 금지(STT 약 1:28:39·30:13)']),
 'y-chest-tube-2014': ('b, e, f(?) – 복원자도 c·f 불확실', '채점 제외(앱) · 올해 기준 a·c·d는 확실히 틀림', ['a 틀림: 공기는 위·액체는 아래(STT 4교시 약 21:18) / c 틀림: 항응고제 꼭 확인(약 27:56) / d 틀림: 늑골 「위쪽」 가장자리(강의록 p.9)', 'b·e(시술 후 chest PA, 기계환기 중 긴장성 기흉)는 올해 수업엔 없음, f(재팽창 폐부종)는 「천천히 빼라」(3교시 약 09:07)와 맞음']),
 'y-abd2-nom-2021': (None, None, ['같은 문제 2019 객23(②④)·2017·2016 주관식(2가지 쓰기)로 반복 출제', '답 그대로 ②④ – 유희철 STT 약 25:11 「가장 중요한 게 빨간 걸로… 혈역학적 안정, 그다음에 복강 내 동반장기 손상」(강의록 p.40·56)']),
}
def yrbox(k):
    if k not in CH: return ''
    o, n, L = CH[k]
    s = '<div class="yr"><b>올해 수업 기준 vs 원형</b> '
    s += ('<span class="chg">원래 답(학습지) %s → 올해 답 %s</span>' % (o, n)) if o else '<span class="same">답 안 바뀜</span>'
    return s + '<ul>' + ''.join('<li>%s</li>' % html.escape(x) for x in L) + '</ul></div>'

def card(tag, stem, ch, ans, basis, exps, k=None, full=True, note='', alab=None):
    n = qno()
    s = '<div class="q"><div class="qh"><span class="no">%d</span> <span class="tag">%s</span></div>' % (n, html.escape(tag))
    s += '<div class="st">%s</div>' % e(stem)
    if k and not k.endswith('vf10d-2016'): s += img_tag(k)
    if ch: s += chgrid(ch)
    s += '<div class="ans"><div class="hl">해설</div>'
    if basis: s += '<div class="bs">%s</div>' % basis
    if note: s += '<div class="bs">%s</div>' % note
    if exps: s += expl(ch, exps, ans, full)
    if k: s += yrbox(k)
    s += '<div class="al">%s</div>' % (alab or '정답 ' + anss(ans))
    s += '</div></div>'
    return s

out = []
# ---------- 1. 정태오 M형 기출 ----------
out.append('<h2>1. 정태오 M형·R형 기출 <small>(모두 고르기 · N가지)</small></h2>')
J = [('y-acls-vf10c-2016', '2016 R38'), ('y-acls-vf10d-2016', '2016 R39'), ('y-acls-asys-2019', '2019 주1'),
     ('y-acls-vfcommon-2019', '2019 주2'), ('y-acls-vf10a-2018', '2018 객34 (공통 보기 8개, 답 1개)'), ('y-acls-vf10b-2018', '2018 객35'), ('y-acls-vf45-2014', '2014 객28'),
     ('y-acls-pea-2014', '2014 객29'), ('y-acls-tdpcase-2013-객25', '2013 객25'), ('y-acls-hqcpr-2021', '2021 주1 · 2020 주2 · 2018 주36 (주관식 5가지)')]
VB = {'y-acls-vf10c-2016': 'VF 지속 10분 = shock → CPR 2분 → shock + epinephrine 1 mg(3–5분마다) → shock + amiodarone 300 mg(다음 150 mg). 그동안 가슴압박·모니터·산소 계속, 제세동은 비동기 200 J(이상성). 동기화·100 J·atropine·adenosine·verapamil 오답(정태오 강의록 p.86–87, STT 약 37:51–40:39).',
      'y-acls-vf10d-2016': '10분 동안 쓴 약 = epinephrine + amiodarone. Mg는 TdP용, atropine은 arrest 알고리즘에서 빠짐, adenosine·verapamil은 SVT용(정태오 강의록 p.86–87, STT 약 40:39).'}
for k, y in J:
    o = items[k]
    note = ''
    if k == 'y-acls-vf10c-2016' or k == 'y-acls-vf10d-2016':
        note = ''
    if o['fl'].get('rd'): note = (note + ' · ' if note else '') + '정답보기 카드(채점 제외)'
    imgk = k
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
                s += '<div class="ans"><div class="hl">해설</div><div class="bs">%s</div>%s<div class="al">정답 %s</div></div></div>' % (
                    html.escape(clean(basis)), expl(list(ch2), exps, ans, False), anss(ans))
                out.append(s)

# ---------- 3. 다른 교수님 ----------
out.append('<h2 class="pb">3. 다른 교수님 <small>(M형 기출 + 변형 포인트)</small></h2>')
O = [('y-airway-etproc-2025', '두아람 2025 객41'), ('y-airway-etadv-2025', '두아람 2025 객42'),
     ('y-mon-hypo-2025', '두아람 2025 객48'), ('y-chest-dia-2025', '김태윤 2025 객6 (조합형)'),
     ('y-chest-rib-2025', '김태윤 2025 객94 (조합형)'), ('y-abd2-prim-2025', '유희철 2025 객93 (조합형)'),
     ('y-abd2-nom-2021', '유희철 2021 객17 (2가지)')]
out.append('<h3>M형 기출 (올해 담당 교수님 출제)</h3>')
for k, y in O:
    o = items[k]
    out.append(card('기출 ' + y, o['stem'], o['choices'], o['ans'], basis_short(o['basis'], 300), o['exps'], k, True))
out.append('<h3>올해 형성평가 중 모두 고르기·N가지 (올해 교수님이 직접 낸 문제)</h3>')
for k, y in [('fh-p04', '두아람 형성평가 4'), ('fh-p05', '김태윤 형성평가 5'), ('fh-yj-22', '윤재철 형성평가 (2가지)')]:
    o = items[k]
    out.append(card(y, o['stem'], o['choices'], o['ans'], html.escape(clean(o['basis'])), o['exps'], k, True))
out.append('<h3>참고 – 다른 교수님 출제지만 올해 담당 단원의 R형</h3>')
o = items['y-chest-tube-2014']
out.append(card('기출 2014 주27(R) 김태윤 단원 · 출제 구자홍', o['stem'], o['choices'], [2, 5, 6], basis_short(o['basis'], 380), o['exps'], 'y-chest-tube-2014', True, alab='학습지 답 ②⑤⑥(b,e,f?) – 불확실·채점 제외'))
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

# ---------- 4. 교차검증 추가분 ----------
out.append('<h2 class="pb">4. 업로드 PDF(M형·R형 완벽정리)와 교차검증해서 추가한 문제</h2>')
out.append('<div class="yr"><b>답이 갈린 곳 – 이 PDF는 올해 수업(강의록·STT) 기준, 업로드 PDF는 2025 AHA 외부 기준</b><ul>'
           '<li>2016 R38 / R39 · 2019 주2: 업로드 PDF는 amiodarone 「200 mg·30 mg」 용량이 틀려서 엄격히 오답 처리 → 이 PDF는 복원 숫자 오류로 보고 정답에 넣음(원래 교수님 정답에 포함, 올해 정태오 STT 약 39:39 「300 mg → 150 mg」). 시험지에 용량이 틀리게 나오면 빼야 함</li>'
           '<li>2019 주1: 업로드 PDF 「③ 단독 최우선, 2가지면 ①③」 → 이 PDF ①③ (같은 결론)</li>'
           '<li>vasopressin: 둘 다 빼는 쪽(업로드 PDF의 「2025 Class 3」 표현은 확인 못 함 – 이 PDF 근거는 정태오 STT 약 40:39)</li>'
           '<li>2013 객24 TdP: 업로드 PDF는 「정태오 녹음 기준 ②⑤」도 같이 씀 → 아래 1번 문제 해설 참고</li></ul></div>')
CH.update({
 'y-acls-tdpcase-2013': (None, None, ['답 그대로 ②④ – 지문이 「반복되었다」(저절로 멈췄다 다시 생김) → 재발 방지 = Mg + overdrive pacing',
     '올해 윤재철 중독 강의록 p.12–13 「torsades → magnesium sulfate, 불응성이면 overdrive pacing」(STT 12/3 약 39:36) – overdrive pacing은 올해 수업에도 있음',
     '정태오 STT 약 44:55 「마그네슘을 줘야 된다」, 약 56:33 「토사드 때는 똑같이 치료하되(무맥 VT처럼 제세동) 마그네슘을 더해서」 → 무맥으로 계속되는 TdP라면 ②⑤. 업로드 PDF의 「②⑤」는 이 발언 기준',
     '시험에서 「맥박 없음·지속」 단서가 있으면 ⑤ 제세동, 「반복·재발 방지」면 ④']),
 'tox30': ('ㄱ, ㄷ, ㅅ (학습지 복원 답)', 'ㄱ, ㄴ, ㅂ', ['학습지 p.144–145(2012 객17 해설, 진영호 ppt 12–13) 목록: unexplained change in mental status / psychiatric patient with sudden decompensation / trauma victim (설명 안 되는 교통사고·추락) / metabolic acidosis of unknown etiology',
     'ㄷ 틀림: 목록은 원인 미상의 대사성 「산증」 – 알칼리증 아님 / ㅅ 틀림: 「과격해지기보다는 갑작스러운 decompensation」(학습지 해설)',
     '올해 윤재철 강의록·STT엔 이 목록이 없음(앱에선 범위 외) – 업로드 PDF 답 ㄱ,ㄴ,ㅂ과 같음']),
 'tox31': (None, None, ['답 그대로 ①④⑤⑥ (업로드 PDF와 같음)',
     '올해 윤재철 STT 약 1:46:35–1:47:28 「anion gap 증가 대사성 산증 = 케톤산증, 젖산혈증, 독성물질, 신부전(STT엔 「심부전」으로 받아써짐) – 4가지 알아야」 → ① DKA',
     '강의록 p.99 salicylate 「early respiratory alkalosis → elevated anion gap metabolic acidosis」 → ④ / p.9 isoniazid 「seizures, metabolic acidosis, protracted coma」 → ⑤',
     '⑥ 에탄올은 올해 수업에선 해독제로만 나옴(AG 원인으론 학습지 MUDPILES) / ② 리튬 = 활성탄 무효·투석 대상 ③ 만니톨 = 삼투압차 ⑧ 파라쿼트 = AG 원인 아님']),
 'y-fluid-dz-2011': (None, None, ['답 ③⑤ – 학습지에 정답 상자 없음, 출제 교수 미상(2011)', '올해 수업엔 없는 역학 문제 – 업로드 PDF도 ③⑤']),
 'cirr': (None, None, ['답 ②③④ – Child-Pugh: encephalopathy, ascites, total bilirubin, albumin, PT(INR) (학습지 p.441, 정연준 강의록 슬라이드 26)',
     '⚠ 정연준 「수술 전 환자 관리」는 오늘(12/9) 5–6교시 – 강의록·STT 아직 안 올라옴 → 학습지 기준. 올라오면 다시 확인 필요',
     '함정: ① direct bilirubin(× – total) ⑤ aPTT(× – PT)']),
 'wound': (None, None, ['④ 창상감염: POD 5–6 rubor·calor·tumor·dolor(발적·열감·종창·통증) / ③ 장액종: 술후 1–2주, 발적·압통 없음, fluctuation, 맑은 노란 액 → aspiration (학습지 p.449–450)',
     '혈종: 통증 O 열감 X, 보라색 변색 / 창상열개: fascia 봉합 기술 오류 / 내장탈출: 응급',
     '⚠ 정연준 「수술 전·후 관리」 12/9 수업 자료 아직 없음 → 학습지 기준. 「킹야마」(2010–2015 거의 매년)'])
})
out.append('<h3 style="break-before:auto">윤재철 단원 (중독·ACLS) – 이전 PDF에서 빠졌던 것</h3>')
o = items['y-acls-tdpcase-2013']
out.append(card('기출 2013 객24 (출제 이경석)', o['stem'], o['choices'], o['ans'], basis_short(o['basis'], 300), o['exps'], 'y-acls-tdpcase-2013', True))
out.append(card('기출 2014 객30 (출제 진영호 · 3가지)', '다음 증상이 나타난 경우 중, 일차적으로 약물 중독을 의심할 수 있는 것들을 고르시오. [3가지]',
    ['ㄱ 갑작스럽게 의식이 변한 30대 남성', 'ㄴ 교통사고지만 사고 원인에 대한 설명이 신뢰가지 않는 20대 남성', 'ㄷ 원인을 알 수 없는 대사성 알칼리증이 나타난 30대 여성',
     'ㄹ 절벽에서 떨어져 대퇴 골절이 나타난 40대 남성', 'ㅁ 갑작스럽게 복통을 호소하는 40대 여성', 'ㅂ 갑작스러운 decompensation 보이는 정신질환 환자 30대 남성', 'ㅅ 응급실에서 난동을 부리는 50대 남성'],
    [1, 2, 6], '', [], 'tox30', True, alab='정답 ㄱ, ㄴ, ㅂ'))
out.append(card('기출 2014 객31 (출제 진영호 · 4개)', '아래 설명된 상태나 약물들 중 음이온 간격이 크고 대사성 산증을 보이는 4개를 고르시오.',
    ['당뇨병성 케톤산증', '리튬', '만니톨', '살리실레이트', '아이소나이아지드', '에탄올', '통풍', '파라쿼트'], [1, 4, 5, 6], '', [], 'tox31', True))
out.append('<h3>양재도·정연준 단원 – 수액·수술 전후 관리</h3>')
o = items['y-fluid-dz-2011']
out.append(card('기출 2011 객13 (2가지)', o['stem'], o['choices'], o['ans'], '', o['exps'], 'y-fluid-dz-2011', True))
out.append(card('기출 2019 객17 정연준 (모두 고르기)', '간경화 환자의 수술 전 확인해야 할 지표를 모두 고르시오.',
    ['Direct bilirubin', 'Total bilirubin', 'Albumin', 'PT', 'aPTT'], [2, 3, 4], '', [], 'cirr', True))
out.append('<div class="common"><div class="cl">R형 공통 답가지 – 정연준 (2015 객51·52 · 2013 주17 · 2012 주5·6 · 2011 주14·15 · 2010 주26·27)</div>%s</div>' % chgrid(
    ['창상열개 (wound dehiscence)', '혈종 (hematoma)', '장액종 (seroma)', '창상감염 (surgical site infection)', '절개헤르니아 (incisional hernia)', '내장탈출 (evisceration)']))
out.append(card('R형 (2015 객51 외)', '수술 후 약 5일경 창상부위에 발적 및 열감이 있고 통증이 있는 종창이 발견되었다.', None, [4], '', [], 'wound', True))
out.append(card('R형 (2015 객52 외)', '수술 후 약 1–2주경 창상부위에 불편감과 종창이 관찰되고 발적이나 열감은 관찰되지 않았다. 종창부위의 촉진 시 출렁거림이 느껴졌다.', None, [3], '장액종 – 술후 1–2주 · 발적·열감 없음 · fluctuation (위 문제 해설 참고)', [], None, True))

CSS = '''
@page{size:A4;margin:11mm 10mm 12mm}
*{box-sizing:border-box}
body{font-family:"WenQuanYi Zen Hei",sans-serif;font-size:8.6pt;line-height:1.38;color:#111;margin:0}
h1{font-size:15pt;margin:0 0 2px}
.sub{color:#555;font-size:8pt;margin-bottom:6px}
h2{font-size:11.5pt;border-bottom:2px solid #222;padding-bottom:2px;margin:8px 0 5px}
h2 small,h3 small{font-weight:normal;color:#666;font-size:8pt}
h3{font-size:9.8pt;margin:0 0 3px;color:#1b4b8a;break-after:avoid;break-before:page}
h2+h3{break-before:auto}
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
.al{font-weight:bold;color:#b00020;text-align:right;margin-top:1px}
.hl{font-weight:bold;color:#555;font-size:7.6pt}
.bs{color:#222}
.ex{color:#333;margin-top:1px}
.ex span{margin-right:5px}
.ex .ok b{color:#666}.ex .xx b{color:#666}
.fig{max-width:62%;max-height:120px;display:block;margin:2px 0}
.vp{margin:0 0 5px;break-inside:avoid}
.vph{font-weight:bold;font-size:9pt;border-left:3px solid #1b4b8a;padding-left:4px}
.vp ul{margin:2px 0 0 0;padding-left:16px}
.vp li{margin:0}
.trap{color:#a35200}
.src{color:#777;font-size:7.3pt}
.yr{background:#fff6e0;border:1px solid #e0b860;border-radius:3px;padding:2px 5px;margin:2px 0}
.yr ul{margin:0;padding-left:15px}.chg{color:#b00020;font-weight:bold}.same{color:#2a7a2a;font-weight:bold}
'''
doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>' % CSS
doc += '<h1>손주술 M형(모두 고르기) 모음</h1><div class="sub">정태오 기출 M·R형 → 정태오 변형 52문제 → 다른 교수님 M형 기출·변형 포인트 · 해설은 전부 올해 수업(강의록·STT) 기준 · 기출은 「올해 vs 원형」 상자에 바뀐 점·원래 답 · 2026-12-09 앱 v86 기준</div>'
doc += '\n'.join(out) + '</body></html>'
open('print/M형_모두고르기.html', 'w').write(doc)
print('questions', Q[0])
