# 💬 메모 답 대상 찾기: python3 memo_check.py memo0.json [memo1.json …]
#  입력 = ArtifactData db_get 으로 받은 memo/<UID>, memo/<UID>~1..~3 문서 JSON({"m":{카드키:{"x":메모,"t":ms}}} 또는 그 바깥 래퍼).
#  출력 = 답이 필요한 카드: (a) 답 파일에 키가 없음 (b) 메모 시각 t > 그 카드 답이 든 마지막 memo_ans_*.py 의 커밋 시각(=답한 뒤 메모를 다시 씀).
#  새 답 파일 이름: memo_ans_<MMDD>_<HHMM>.py (KST) – 빌드가 이름순(=시각순)으로 읽어 같은 카드 답을 이어 붙임.
import sys,json,glob,os,subprocess,importlib,datetime
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
def find_m(o):
  if isinstance(o,dict):
    if 'm' in o and isinstance(o['m'],dict): return o['m']
    for v in o.values():
      r=find_m(v)
      if r is not None: return r
  return None
M={}
for f in sys.argv[1:]:
  m=find_m(json.load(open(f))) or {}
  for k,v in m.items():
    if v and (v.get('x') or '').strip() and (k not in M or v.get('t',0)>M[k].get('t',0)): M[k]=v
ANS={}   # 키(en- 뺀 것) → 가장 늦은 답 파일 커밋 시각(ms)
for p in sorted(glob.glob(D+'/memo_ans_*.py')):
  ct=subprocess.run(['git','log','-1','--format=%ct','--',os.path.basename(p)],cwd=D,capture_output=True,text=True).stdout.strip()
  ms=int(ct)*1000 if ct else 10**15   # 커밋 안 된 파일 = 방금 답함
  for k in getattr(importlib.import_module(os.path.basename(p)[:-3]),'A',{}): ANS[k]=max(ANS.get(k,0),ms)
kst=lambda ms:datetime.datetime.fromtimestamp(ms/1000,datetime.timezone(datetime.timedelta(hours=9))).strftime('%m/%d %H:%M')
need=[]
for k,v in sorted(M.items(),key=lambda kv:kv[1].get('t',0)):
  b=k[3:] if k.startswith('en-') else k; t=v.get('t',0)
  if b not in ANS: need.append((k,'새 메모',t,v['x']))
  elif t>ANS[b]: need.append((k,'답 뒤 다시 씀(답 %s)'%kst(ANS[b]),t,v['x']))
print('메모',len(M),'답 필요',len(need))
for k,why,t,x in need: print('-',k,why,kst(t) if t else '?','|',x.replace('\n',' ')[:200])
