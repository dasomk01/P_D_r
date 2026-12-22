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
