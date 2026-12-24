# 내분비-대사학 2차 문풀 – python3 build_endo2.py → endo2-app.html
# 1차와 같은 소스(L_*.py·q*·y*…)를 build_endo.py 로 빌드한 뒤, 2차 시험 범위(ex 2·12) 카드만 뽑아 따로 만든다.
#  - ex 2  = 섹션 날짜 12/22–12/28 수업(새 L_*.py 의 SEC 이름을 「12/22 · …」로)
#  - ex 12 = 1차 수업에서 교수님이 「2차」라고 한 것(ex2_*.py EX2·EXB)
# 앱 키 endo2-app(저장소·기록이 1차 앱과 따로). 2차 시험 12/29(Somed 시간표).
import os,re,json,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from mk import build
if not os.environ.get('SKIP1'):
  r=subprocess.run([sys.executable,D+'/build_endo.py'],capture_output=True,text=True)
  print(r.stdout[-3000:]); print(r.stderr[-2000:])
  if r.returncode: sys.exit('build_endo.py 실패')
h=open(D+'/endo-app.html',encoding='utf-8').read()
Q=json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>',h,re.S).group(1))
G=json.loads(re.search(r'<script id="sgdata"[^>]*>(.*?)</script>',h,re.S).group(1))
IM=json.loads(re.search(r'<script id="imgdata"[^>]*>(.*?)</script>',h,re.S).group(1)) if '<script id="imgdata"' in h else None
Q2=[q for q in Q if q.get('ex') in (2,12)]
if IM is not None:   # 그림 번호(#n) → 원래 data URI 로 되돌려 다시 넣음
  for q in Q2: q['imgs']=[IM[int(s[1:])] if isinstance(s,str) and s.startswith('#') else s for s in q['imgs']]
# 1차 섹션에 있던 카드는 2차 앱에서 해당 2차 수업 섹션으로 옮겨 붙임(ex2_from1.py SEC2, 12/18 당뇨 → 12/22 진단)
import glob,importlib
SEC2={}   # ex2_re.py: 2차 안 재배치(학습지 단원 ≠ 올해 수업, 12/24 사용자)
for _p in sorted(glob.glob(D+'/ex2_*.py')): SEC2.update(getattr(importlib.import_module(os.path.basename(_p)[:-3]),'SEC2',{}))
_SP={}   # 섹션 → 그 수업 교수(티야 카드 기준, 옮기기 전 값으로)
for x in sorted(Q2,key=lambda x:x['area']=='야마'):   # 티야 먼저, 없으면(12/28 수업 전) 그 섹션 본래 야마
  if x.get('ex')==2 and x['k'][3:] not in SEC2: _SP.setdefault(x['sec'],x['prof'])
for q in Q2:
  s=SEC2.get(q['k'][3:]) or ('12/22 · 당뇨병 진단 및 증상' if q['sec'].startswith('12/18 · 당뇨') else None)
  if s and s!=q['sec']: q['meta']=('📍 학습지는 「'+q['sec']+'」 단원 – 올해는 이 수업에서 다룸 · ' if q.get('ex')==2 else '📦 1차 「'+q['sec']+'」에서 옮겨 옴 · ')+q.get('meta',''); q['sec']=s; q['prof']=_SP.get(s,q['prof'])
# 📍 2차 안 재배치 카드(ex2_zre.py): 새 수업에서 다루니 범위외·읽기 표시와 옛 「범위 안/밖·올해 담당」 메모를 걷어냄
import ex2_zre as _Z
for q in Q2:
  if q['k'][3:] in _Z.SEC2:
    q['fl']={f:v for f,v in (q.get('fl') or {}).items() if f not in ('oos','rd')}
    q['notes']=[re.sub(r' — 올해 담당 .*$','',n) for n in q.get('notes',[]) if not n.startswith(('✅ 범위','🚫 범위','📖'))]
# 📦 옮겨 온 1차 카드의 「2차 수업 기준」 해설: ex2n_<코드>.py N2={카드키(en- 뺀 것):'해설'} → 2차 앱에서만 해설 맨 앞에(1차 앱은 그대로)
N2={}
for _p in sorted(glob.glob(D+'/ex2n_*.py')): N2.update(getattr(importlib.import_module(os.path.basename(_p)[:-3]),'N2',{}))
from terms import fixall
# 🎓 2차 야마 쉬운 해설(1차와 같은 형식: 🧩·정답·①–⑤·📒·📝): easy2_<코드>.py EZ2={카드키:'…'} → 기존 🎓 칸·N2 를 대신함(12/24 사용자 「해설 1차처럼」)
EZ2={}
for _p in sorted(glob.glob(D+'/easy2_*.py')): EZ2.update(getattr(importlib.import_module(os.path.basename(_p)[:-3]),'EZ2',{}))
for q in Q2:
  _e=EZ2.get(q['k'][3:])
  if _e and q['area']=='야마':
    _ps=[s for s in q.get('basis','').split('\n\n') if s.strip() and not s.startswith('🎓')]
    _tb=[s for s in _ps if s.startswith('📌')]; _rest=[s for s in _ps if not s.startswith('📌')]
    q['basis']='\n\n'.join(_tb+['🎓 2차 수업 기준 (선지별)\n'+fixall(_e).strip()]+_rest); q['_ez2']=1
for q in Q2:
  if q['k'][3:] in N2 and not q.get('_ez2'): q['basis']='🎓 2차 수업 기준\n'+fixall(N2[q['k'][3:]]).strip()+'\n\n'+q.get('basis','')
print('2차 수업 기준 해설(옮겨 온 카드)',sum(1 for q in Q2 if q['k'][3:] in N2),'/',len(N2),'키없음',[k for k in N2 if 'en-'+k not in {q['k'] for q in Q2}])
ORD=[q['sec'] for q in Q if q.get('ex')==2]; ORD=list(dict.fromkeys(ORD))
Q2=[q for _,q in sorted(enumerate(Q2),key=lambda t:(ORD.index(t[1]['sec']) if t[1]['sec'] in ORD else 99,0 if t[1].get('ex')==2 else 1,t[0]))]
secs=[];[secs.append(q['sec']) for q in Q2 if q['sec'] not in secs]
G2={s:G[s] for s in secs if s in G}
# mk.build 가 다시 계산하는 값(fl 등)을 잃지 않게 카드 그대로 넣음
items=[dict(q,excl=False) for q in Q2]
for i,q in zip(items,Q2):
  for f in ('oos','tyb','fh','fv','rd','top'):
    if (q.get('fl') or {}).get(f): i[f]=True
n=build(items,'내분비-대사학 2차 문풀','endo2-app',D+'/endo2-app.html',sg=G2)
# mk.build 가 덮어쓴 fl 에 원래 fl(nost·chg·yh6 등)을 합쳐 다시 씀
h2=open(D+'/endo2-app.html',encoding='utf-8').read()
m=re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)',h2,re.S); Q3=json.loads(m.group(2))
for a,b in zip(Q3,Q2): a['fl']=dict(b.get('fl') or {},**(a.get('fl') or {})); a['ans']=b['ans']; a['notes']=b['notes']
h2=h2[:m.start(2)]+json.dumps(Q3,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+h2[m.end(2):]
open(D+'/endo2-app.html','w',encoding='utf-8').write(h2)
import collections
print('2차 카드',len(Q3),collections.Counter(q['area'] for q in Q3),'섹션',secs,'크기',len(h2.encode()))
