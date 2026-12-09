# 손상과 주술기의학(손주술) 문풀 빌드 – 이과 앱(quiz-app/ent)과 같은 구조.  python3 build_sonju.py → sonju-app.html
# 출력의 errs·dup·구역누락·answer-much-longer 가 모두 비어야 한다.
import importlib,sys,json,collections,os,re,difflib,glob,hashlib,random,base64
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from mk import build
def opt(mod,name,default):
  return getattr(importlib.import_module(mod),name) if os.path.exists(D+'/'+mod+'.py') else default
def gl(pat,name):
  o={}
  for p in sorted(glob.glob(D+'/'+pat)):
    try: o.update(getattr(importlib.import_module(os.path.basename(p)[:-3]),name,{}))
    except Exception as e: print('⚠ 읽기 실패(건너뜀)',os.path.basename(p),repr(e)[:120])
  return o
from lessons import MODS,YMODS,YSEC,YSRC,PRE,PREFAM   # 수업 순서·야마 구역 배치(lessons.py)
# 범위외 재검토(사용자 12/8 「범위외 한 번 더 – 다른 교수님 문제면 그 수업으로, 애매한 옛 문제는 정답·해설 보기로」): audit/mv/rv_*.json
RVF={};RVK={}
for _f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__))+'/audit/mv/rv*.json')):
  for _e in json.load(open(_f)):
    if _e.get('k'): _ks=[_e['k']]
    elif _e.get('keys'): _ks=_e['keys']
    else: RVF[_e['fam']]=_e; continue
    for _k in _ks:   # 판정(verdict)이 적힌 새 재판정(rv_wound.json, 12/9 강의록 PDF 대조)이 옛 카드별 판정보다 우선
      _k=_k if _k.startswith('sj-') else 'sj-'+_k
      if _e.get('verdict') or not RVK.get(_k,{}).get('verdict'): RVK[_k]=_e
def rvdec(f,k): return RVK.get(k) or RVF.get(f)
def gll(pat,name):   # {모듈:[튜플]} 을 파일끼리 이어 붙임(같은 모듈 키가 여러 파일에 있어도 안 덮어씀)
  o={}
  for p in sorted(glob.glob(D+'/'+pat)):
    try:
      for k,v in getattr(importlib.import_module(os.path.basename(p)[:-3]),name,{}).items(): o.setdefault(k,[]).extend(v)
    except Exception as e: print('⚠ 읽기 실패(건너뜀)',os.path.basename(p),repr(e)[:120])
  return o
TQ=gll('tq_*.py','TQ'); CGK=gl('tq_*.py','CGK')
OVR=gl('area_*.py','OVR')   # {티야키:('티야'|'탈야', 근거)}
AREA_DEFAULT_TAL=False     # 티야방 내용을 문제로 만든 티야 {수업 모듈:[튜플]}
FQ=gll('fq_*.py','FQ')      # 🤍 형성평가 원문 {수업 모듈:[튜플]}
FIX=gl('fix_choices*.py','FIX')   # 길이로 정답이 티 나지 않게 다시 쓴 선지 {키:[선지5]}
EXP=gl('yexp_*.py','EXP'); CLS=gl('yexp_*.py','CLS')
TYB=opt('tyb','TYB',{})
IMG=gl('yimg_*.py','IMG'); INOTE=gl('yimg_*.py','NOTE')
YX=gl('yx_*.py','X')
AF=gl('ansfix*.py','F'); MA=gl('memo_ans*.py','A')
DROPN=gl('ansfix*.py','DROP')   # {카드키:[지울 노트 머리말]} – 정답 수정 뒤 앞뒤가 안 맞게 된 옛 노트 정리
_IC={}
def _small(f):   # 앱 용량(16MB 한도) 때문에 그림을 폭 1000px·JPEG 품질 62로 줄여 넣음(원본 img/는 그대로)
  if f in _IC: return _IC[f]
  from PIL import Image; import io
  im=Image.open(D+'/'+f).convert('RGB')
  if im.width>1000: im=im.resize((1000,round(im.height*1000/im.width)),Image.LANCZOS)
  bf=io.BytesIO(); im.save(bf,'JPEG',quality=62,optimize=True,progressive=True)
  _IC[f]='data:image/jpeg;base64,'+base64.b64encode(bf.getvalue()).decode(); return _IC[f]
def imgs(k): return [_small(f) for f in IMG.get(k,[])]
P='sj-'

def N(t): return re.sub(r'[\s\W_]+','',t.lower())
def R(a,b): return difflib.SequenceMatcher(None,N(a),N(b)).ratio()
def same(c,s,ch,ans):   # 글자 하나라도 다르면 다른 카드(공백·문장부호만 무시)
  return bool(c['ans']) and bool(ans) and N(c['stem'])==N(s) and [N(x) for x in c['ch']]==[N(x) for x in ch] and sorted(c['ans'])==sorted(ans)
def near(c,s,ch,ans):   # 예전 자동 합침 기준 – 이제는 합치지 않고 「부모」로만 기록해 해설·그림·판정을 물려받음
  if not c['ans'] or not ans or R(c['stem'],s)<0.8 or len(c['ch'])!=len(ch): return False
  if R(' '.join(c['ch'][a-1] for a in c['ans']),' '.join(ch[a-1] for a in ans))<0.85: return False
  return min(R(x,y) for x,y in zip(c['ch'],ch))>=0.9
def cfnote(cf,prof):
  g=collections.OrderedDict()
  for y in sorted(cf,reverse=True): g.setdefault(cf[y] or '미상',[]).append(y)
  if not g: return None
  t='✍️ 출제: '+' / '.join(p+(' 교수님' if p!='미상' else '')+' ('+'·'.join(ys)+')' for p,ys in g.items())
  if any(p not in (prof,'미상') and p not in prof for p in g): t+=' — 올해 담당 '+prof+' 교수님과 다른 교수님 출제 포함'
  return t
TAG={'c':' 🎓올해 수업','w':' 📚학습지에만(올해 수업엔 없음)','k':' 🧠수업 외 지식(학습지·올해 수업 모두 없음)'}
def yexps(c):
  y,n=c['ys'][0].split(); x=YX.get((c['f'],int(y),n))
  if not x: return []
  if len(x)!=len(c['ch']): print('YX 선지 수 불일치',c['f'],y,n); return []
  return [t+TAG[g] for t,g in x]
PARENT={}
def diffnote(p,c):
  a,b=p['stem'].split(),c['stem'].split(); sm=difflib.SequenceMatcher(None,[N(x) for x in a],[N(x) for x in b]); d=[]
  for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal': d.append('「'+' '.join(a[i1:i2])+'」→「'+' '.join(b[j1:j2])+'」' if op=='replace' else ('「'+' '.join(a[i1:i2])+'」 없음' if op=='delete' else '「'+' '.join(b[j1:j2])+'」 추가'))
  for x,y2 in zip(p['ch'],c['ch']):
    if N(x)!=N(y2): d.append('선지 「'+x+'」→「'+y2+'」')
  if sorted(p['ans'])!=sorted(c['ans']): d.append('학습지 정답 '+'·'.join(map(str,p['ans']))+' → '+'·'.join(map(str,c['ans'])))
  return ' / '.join(d[:4])+(' …' if len(d)>4 else '') if d else '띄어쓰기·문장부호 외 차이 없음'
def secof(code):
  if code in PRE: return PRE[code][:2]
  return importlib.import_module(YSEC[code]).SEC

def yama():
  cards=[];fam=collections.defaultdict(list)
  for m in YMODS:
    for sec,f,y,n,stem,ch,ans,basis,notes,prof in importlib.import_module(m).Y:
      yl='%d %s'%(y,n)
      if stem is None and ans is None:            # 바로 앞 해와 같은 문제
        c=fam[f][-1]; c['ys'].append(yl); c['cf'][str(y)]=prof; c['notes']+=list(notes or []); continue
      if stem is None:                             # 문제·선지는 앞과 같고 정답만 다른 해 → 따로 카드
        stem,ch=fam[f][-1]['stem'],fam[f][-1]['ch']; basis=basis or fam[f][-1]['basis']
      excl=not ans and bool(ch)
      for c in fam[f]:
        if not excl and same(c,stem,ch,ans): c['ys'].append(yl); c['cf'][str(y)]=prof; c['notes']+=list(notes or []); break
      else:
        par=next((d for d in fam[f] if not excl and near(d,stem,ch,ans)),None)
        c=dict(m=m,sec=PREFAM.get(f,sec),f=f,ys=[yl],stem=stem,ch=ch,ans=ans,basis=basis,notes=list(notes or []),excl=excl,cf={str(y):prof},par=par)
        fam[f].append(c);cards.append(c)
  out=collections.defaultdict(list);seen=set()
  for c in cards:
    k='y-'+c['f']+'-'+c['ys'][0].split()[0]
    if k in seen: k+='-'+c['ys'][0].split()[1]
    seen.add(k); c['k']=k
  for c in cards:
    d=rvdec(c['f'],'sj-'+c['k'])
    if d and (d['act']=='move' or (d['act']=='read' and d.get('to_code'))): c['sec']=d['to_code']
  for c in cards:
    allys=[y for d in fam[c['f']] for y in d['ys']]
    rep=len({y.split()[0] for y in allys})
    k=c['k']; p=c.get('par'); pk=p['k'] if p else None
    if pk: PARENT[k]=pk
    notes=list(dict.fromkeys(c['notes']))
    if p: notes=['✂️ '+p['ys'][0]+' 문제와 글자가 조금 달라 따로 채점하는 카드: '+diffnote(p,c)]+notes
    if len(c['ys'])>1: notes=['같은 문제(문제·선지 거의 동일): '+' · '.join(c['ys'][1:])]+notes
    if c['excl']: notes=notes+['학습지 정답 그대로는 채점하지 않고, 확인되면 반영할게요.']
    tb=TYB.get(k) or (TYB.get(pk) if pk else None) or TYB.get('fam:'+c['f']);ex=EXP.get(k) or (EXP.get(pk,{}) if pk else {});cls=ex.get('cls') or CLS.get(c['f'])
    parts=['📌 티야방('+tb[0]+'): '+tb[1]] if tb else []
    if cls: parts.append('🎓 올해 수업 기준: '+cls)
    parts.append('📚 학습지 해설: '+ex['wb'] if ex.get('wb') else '📚 학습지 해설 요약: '+c['basis'])
    sec,prof=secof(c['sec'])
    cn=cfnote(c['cf'],prof)
    if cn: notes=[cn]+notes
    out[c['sec']].append(dict(k=P+k,fam=c['f'],area='야마',prof=prof,sec=sec,meta='근거: '+YSRC[c['sec']],tyb=bool(tb),
      year=c['ys'][0],type='객' if c['ch'] else '주',rep=rep,repyears=' · '.join(y for y in allys if y!=c['ys'][0]) if rep>1 else '',
      stem=c['stem'],choices=c['ch'],ans=c['ans'],excl=c['excl'],imgs=imgs(k) or (imgs(pk) if pk else []),vis=[],notes=notes,basis='\n\n'.join(parts),exps=yexps(c) or (yexps(p) if p and len(p['ch'])==len(c['ch']) else []),ai='',ymod=c['m']))
  return out

Y=yama()
items=[];errs=[]
def tiya(m):
  M=importlib.import_module(m); sec,prof=M.SEC
  for t in M.Q+TQ.get(m,[])+FQ.get(m,[]):
    area,k,stem,ch,ans,basis,exps,src=t[:8]; qn=list(t[8]) if len(t)>8 else []
    ch=FIX.get(k,ch)
    r=random.Random(int(hashlib.md5(k.encode()).hexdigest(),16)); idx=list(range(len(ch)))
    if area=='형성평가' and not stem.startswith(('🤍','💜')): stem='🤍형성평가 '+stem
    if '원문' not in src: r.shuffle(idx)   # 형성평가 원문은 선지 순서 그대로
    multi=isinstance(ans,(list,tuple))   # R형(모두 고르기, 사용자 12/9 「정태오 M형 변형」): 정답 여러 개·선지 6–15개
    ch=[ch[i] for i in idx]; exps=[exps[i] for i in idx]
    ansL=sorted(idx.index(a-1)+1 for a in ans) if multi else [idx.index(ans-1)+1]; ans=ansL[0]
    if multi:
      if not (6<=len(ch)<=15 and len(exps)==len(ch) and 1<=len(ansL)<len(ch)): errs.append((k,len(ch),len(exps),ansL))
    elif not (len(ch)==5 or '원문' in src and len(ch) in (4,5)) or len(exps)!=len(ch) or not 1<=ans<=len(ch): errs.append((k,len(ch),len(exps),ans))
    tb=TYB.get(k)
    if not tb and src.startswith('티야방'): tb=(src.split()[1],'')
    if tb and tb[1]: basis='📌 티야방('+tb[0]+'): '+tb[1]+'\n\n'+basis
    topic=area if area not in ('티야','형성평가','출제경향','탈야') else ''
    if k in OVR: area=OVR[k][0]   # area_*.py: 티야(교수님이 강조한 것) / 탈야(강조 안 한 나머지 강의록) 판정
    if area!='형성평가' and (src.startswith('티야방') or k in TYB): area='티야'   # 티야방에 나온 건 모두 티야(사용자 12/5)
    elif area not in ('형성평가','탈야'): area='탈야' if AREA_DEFAULT_TAL else area
    cg=area=='출제경향' or src.startswith('🔥') or k in CGK
    if area not in ('형성평가','탈야'): area='티야'   # 탈야 = 강의록 전체 커버(강조 안 한 것까지) 문제   # 영역은 티야·야마·형성평가만(이과 앱과 같음). 소주제는 근거 줄 앞에 표시
    if k in CGK: basis='🔥 출제경향: '+CGK[k]+'\n\n'+basis   # 🔥 출제경향 예상문제 – 수업 티야 안에 두고 칩으로도 모음
    cg=k.startswith('dv-')   # 🔍 두아람식 함정 변형(사용자 12/6) – 티야 안에 두고 칩으로 모음. (예전 🔥 출제경향 칩은 12/3에 없앰)
    if cg: src='🔍 함정 변형 · '+src
    fv=k.startswith('fv-')   # 🤍 형성평가 변형 태그(사용자 12/8 「안 헷갈리게」)
    # cg=False   # 출제경향 예상문제도 그냥 티야(사용자 요청 12/3) – 🔥 표시·칩 없음, 근거 줄의 교수 발언은 그대로
    items.append(dict(k=P+k,area=area,prof=prof,sec=sec,cg=cg,fv=fv,meta=('📍티야 출처: '+OVR[k][1]+' · ' if area=='티야' and k in OVR and not tb else '')+('📌티야방 · ' if tb else '')+(topic+' · ' if topic else '')+'근거: '+src,tyb=bool(tb),
      year='',type='객',rep=1,stem=stem,choices=ch,ans=ansL,imgs=imgs(k),vis=[],notes=qn,basis=basis,exps=exps,ai=''))
for m in MODS:
  tiya(m)
  for ys,ym in YSEC.items():
    if ym==m: items+=Y[ys]
  for ys,v in PRE.items():
    if v[2]==m: items+=Y[ys]
for ys,v in PRE.items():          # 아직 수업 전이고 붙일 수업도 없는 구역 → 맨 뒤
  if v[2] is None: items+=Y[ys]
for i in items:
  if i['area']=='야마' and not i.get('excl') and i['choices'] and (not i['ans'] or max(i['ans'])>len(i['choices'])): errs.append(i['k'])
_AU=[e for f in sorted(glob.glob(D+'/audit/g*.json')) for e in json.load(open(f))]
L=len(P)
NOINH=gl('ansfix*.py','NOINH')   # {카드키:사유} – 부모 카드의 정답 수정을 물려받지 않을 카드
def own(k): return k if k in AF or k in NOINH or k not in PARENT else PARENT[k]
for e in _AU:   # 강의록 전수 점검 결과 {key,current,proposed,type,confidence,reason_ko,fix_text}
  for i in items:
    if own(i['k'][L:])!=e['key']: continue
    ft=e.get('fix_text')
    if ft and i['choices'] and 1<=ft['choice']<=len(i['choices']):
      c=i['choices'][ft['choice']-1]; i['choices'][ft['choice']-1]=c.replace(ft['from'],ft['to']) if ft['from'] in c else c
    hm=e['confidence'] in ('high','medium')
    if hm and e['type'] in ('wrong','multi','excl-resolved') and e.get('proposed') and i['choices']:
      if sorted(e['proposed'])!=sorted(i['ans']): i['ans']=list(e['proposed']); i['excl']=False; i['notes']=['✏️ 정답 수정(강의록 점검): '+'·'.join('①②③④⑤'[n-1] for n in e['proposed'])+(' (복수정답 – 모두 골라야 정답)' if len(e['proposed'])>1 else '')]+list(i['notes'])
    if hm and e['type']=='none' and i['choices']:
      i['ans']=[]; i['excl']=True; i['notes']=['✏️ 맞는 답이 없는 문항(강의록 점검) – 채점 안 함']+list(i['notes'])
    i['notes']=list(i['notes'])+['🔎 강의록 점검('+e['confidence']+'): '+e['reason_ko']]
for i in items:
  _k=own(i['k'][L:])
  if _k in AF:   # 수동 정답 수정 {카드키:([새 정답],사유)} – 정답 [] = 해석이 갈려 채점 제외 (나뉜 카드는 부모 판정을 물려받음)
    i['ans'],_r=AF[_k]; _r=_r+(' (원래 함께 묶였던 '+_k[2:]+' 카드 판정을 그대로 적용)' if _k!=i['k'][L:] else ''); i['excl']=not i['ans']; i['notes']=[n for n in i['notes'] if not n.startswith(('✏️ 정답 수정(강의록 점검','✏️ 맞는 답이 없는'))]; i['notes']=[('✏️ 정답 수정(강의록·수업 기준): ' if i['ans'] else '⚖️ 해석이 갈려 채점 안 함: ')+_r]+list(i['notes'])
for i in items:   # 정답 수정으로 다시 채점하게 된 카드: 옛 「채점 제외」 안내가 남아 헷갈리지 않게 정리
  _k=own(i['k'][L:])
  if _k in DROPN: i['notes']=[n for n in i['notes'] if not any(n.startswith(x) for x in DROPN[_k])]
  if _k in AF and i['ans']:
    i['notes']=[n for n in i['notes'] if n!='학습지 정답 그대로는 채점하지 않고, 확인되면 반영할게요.']
    i['notes']=[n+' (→ 지금은 위 ✏️ 정답 수정대로 채점해요)' if '채점 제외' in n and not n.startswith('✏️') else n for n in i['notes']]
for i in items:
  if i['k'][L:] in MA: i['notes']=list(i['notes'])+['💬 메모 답 – \n'+MA[i['k'][L:]]]
  _nk=i['k'][L:] if i['k'][L:] in INOTE else own(i['k'][L:])   # 나뉜 카드는 자기 그림 노트가 있으면 그것을, 없으면 부모 것을
  if _nk in INOTE: i['notes']=list(i['notes'])+[INOTE[_nk]]
  if i['k'][L:] in NOINH: i['notes']=['⚖️ '+NOINH[i['k'][L:]]]+list(i['notes'])
# 🚫 범위외: 야마 수업 배치 전수 점검(12/7, audit/mv/out*.json)에서 「올해 어느 수업(강의록·STT)에서도 안 다룸」으로 나온 묶음.
# 강상율(wound-*)은 12/9 강의록 PDF 2개(「Wound Healing-1」 81쪽·「Principle of Operative Surgery」 118쪽)를 실제 쪽까지 대조해 다시 판정 → out0의 28묶음 중 18개는 recheck_wound.json으로 범위 안, 나머지는 rv_wound.json 판정(범위 밖·읽기 카드)을 따름. 수액(fluid-*)은 12/9 양재도 수액치료·영양 수업 뒤 다시 판정하려고 아직 뺌.
OOSF=set()
for _f in sorted(glob.glob(D+'/audit/mv/out*.json')): OOSF|=set(json.load(open(_f))['not_taught'])
OOSF={f for f in OOSF if not f.startswith('fluid-')}
for _f in sorted(glob.glob(D+'/audit/mv/recheck_*.json')): OOSF-={e['fam'] for e in json.load(open(_f)) if e.get('move')}   # 새 수업이 다룬 묶음은 범위 안으로(recheck_wound.json = 강상율 강의록 PDF 대조)
_RDN='📖 읽기 카드 – 선지 중 하나 정도만 올해 수업에 나와서 풀지 않고 정답·선지 해설만 보고 넘어가게 했어요(12/8 재검토). '
for i in items:
  if i['area']!='야마': continue
  inO=i.get('fam') in OOSF; d=rvdec(i.get('fam'),i['k'])
  if d and d.get('verdict'):   # 12/9 재판정(rv_wound.json): 판정과 근거를 모든 카드에 보여 줌
    a=d['act']; _ev=d.get('evidence','')
    if a=='keep': i['notes']=list(i['notes'])+['✅ 범위 안 – 올해 수업에서 다룸(12/9 강의록 PDF·STT 대조): '+_ev]; continue
    if a=='read': i['rd']=True; i['notes']=list(i['notes'])+['📖 일부만(읽기 카드) – 선지 일부만 올해 수업에 나와 풀지 않고 정답·해설만 보고 넘어가게 했어요(12/9 강의록 PDF·STT 대조): '+_ev]; continue
    i['rd']=True; i['oos']=True; i['notes']=list(i['notes'])+['🚫 범위 외 – 올해 수업(강의록·STT)에서 다루지 않은 내용(12/9 강의록 PDF·STT 대조): '+_ev+' 「범위외 빼기」로 숨길 수 있어요.']; continue
  if d:
    a=d['act']
    if a in ('move','back','keep'):
      if inO: i['notes']=list(i['notes'])+['🔁 범위외 재검토(12/8) – 올해 수업에서 다룸: '+d.get('evidence','')]
      continue
    if a=='read' and d.get('n_in',0 if inO else 1)>=1:
      i['rd']=True; i['notes']=list(i['notes'])+[_RDN+d.get('evidence','')]; continue
    if a in ('read','oos'): i['rd']=True; inO=True
  if inO:
    i['oos']=True; i['notes']=list(i['notes'])+['🚫 범위 외 – 올해 수업(강의록·STT)에서 다루지 않은 내용(12/7 전수 점검). 「범위외 빼기」로 숨길 수 있어요.']
print('범위외', sum(1 for i in items if i.get('oos')), '장 /', len(OOSF), '묶음', '읽기카드', sum(1 for i in items if i.get('rd')), '재검토 묶음',len(RVF),'카드',len(RVK))
# 🧭 교수별 출제 방식 노트(pnote_*.py PN)
PN=gl('pnote_*.py','PN')
for i in items:
  k=i['k'][3:]; n=PN.get(k) or PN.get('fam:'+(i.get('fam') or ''))
  if n: i['notes']=list(i['notes'])+[n]
pnmiss=[k for k in PN if not any((i['k'][3:]==k or 'fam:'+(i.get('fam') or '')==k) for i in items)]
print('교수별 노트', sum(1 for i in items if any(x.startswith('🧭') for x in i['notes'])), '장 키없음', pnmiss)
from terms import fixall   # STT 음차어 → 한글(영어) (사용자 12/6)
for i in items:
  for f in ('meta','basis','notes','exps')+(('stem','choices') if i['area']!='야마' else ()): i[f]=fixall(i[f])
# ✂ 티야 정리(사용자 12/8 「티야 양이 많다 – 중복·쓸데없는 것 점검」): audit/trim/drop*.json 의 키를 뺀다(사유 기록).
DROP={e['k']:e.get('why','') for f in sorted(glob.glob(D+'/audit/trim/drop*.json')) for e in json.load(open(f))}
_nb=len(items); items=[i for i in items if not (i['area']=='티야' and i['k'][3:] in DROP)]
print('티야 정리', _nb-len(items), '/', len(DROP), '키없음', [k for k in DROP if not k.startswith(('y-',))][:0])
keys=[i['k'] for i in items]; dup=[k for k,c in collections.Counter(keys).items() if c>1]
lost=[s for s in Y if s not in YSEC and s not in PRE]
print(len(items),collections.Counter(i['area'] for i in items),'errs',errs,'dup',dup,'구역누락',lost)
ym=[i for i in items if i['area']=='야마']
print('야마',len(ym),'킹야(2회)',sum(i['rep']==2 for i in ym),'킹킹야(3회+)',sum(i['rep']>=3 for i in ym),'확인필요',len([i for i in ym if i.get('excl')]))
ny=[i for i in items if i['area'] not in ('야마','형성평가')]
print('정답위치',sorted(collections.Counter(i['ans'][0] for i in ny).items()))
long=[i['k'] for i in ny if len(i['ans'])==1 and len(i['choices'][i['ans'][0]-1])>1.6*max(len(c) for j,c in enumerate(i['choices']) if j!=i['ans'][0]-1)]
print('answer-much-longer',len(long),long)
print('야마 선지별 해설',sum(bool(i['exps']) for i in ym if i['choices']),'/',sum(1 for i in ym if i['choices']))
STEMX=gl('stemfix_*.py','STEMX')   # {카드키(sj- 뺀 것): 새 문제 글} – 흐린 그림 등 보완(사용자 메모)
for i in items:
  if i['k'][len(P):] in STEMX: i['stem']=STEMX[i['k'][len(P):]]
print('문제 글 보완',sum(1 for i in items if i['k'][len(P):] in STEMX),'/',len(STEMX))
noimg=[i['k'] for i in items if not i['imgs'] and any('그림 문항' in n for n in i['notes'])]
print('그림',sum(bool(i['imgs']) for i in items),'주관식',len([i for i in ym if not i['choices']]),'IMG키없음',[k for k in IMG if P+k not in keys and k not in DROP],'그림문항인데그림없음',noimg)
for i in items:
  if i['area']=='형성평가': i['fh']=True
  if i['area']!='야마' and any(n.startswith('국시 기출') for n in i['notes']): i['fh']=i['ks']=True
print('메모 답',sum(any(n.startswith('💬 메모 답') for n in i['notes']) for i in items),'/',len(MA),'키없음',[k for k in MA if P+k not in keys])
print('형성평가',sum(bool(i.get('fh')) and not i.get('ks') for i in items),'국시',sum(bool(i.get('ks')) for i in items))
try:
  import jy4 as _J4   # 정연준 「시험 4문제」 주제 표시 → 칩 🎯
  for i in items:
    if i.get('fam') in _J4.FAMS or i['k'][len(P):] in _J4.KEYS: i['jy4']=True
  print('정연준 4문제 주제',sum(bool(i.get('jy4')) for i in items))
except ImportError: pass
try:   # 유희철 영어 선지 → 고르면 선지 밑 해설 앞에 한글 뜻(12/9 사용자 「영어 못 하니까」)
  _KO=json.load(open(D+'/ko_yhc.json'))
  for i in items:
    _m=_KO.get(i['k'][len(P):])
    if not _m: continue
    _e=list(i.get('exps') or [])+['']*(len(i['choices'])-len(i.get('exps') or []))
    i['exps']=['🇰🇷 '+_m[c]+(' · '+_e[j] if _e[j] else '') if c in _m else _e[j] for j,c in enumerate(i['choices'])]
except FileNotFoundError: pass
if os.environ.get('DUMP'): json.dump(items,open(os.environ['DUMP'],'w'),ensure_ascii=False)
if not items:   # 빈 앱: 안내 카드 하나
  items=[dict(k=P+'hello',area='안내',prof='',sec='시작',meta='',year='',type='주',rep=1,stem='손상과 주술기의학 문풀 앱이 준비됐어요. 수업이 끝날 때마다 티야(수업 기반)·야마(학습지 기출)를 채워 갈게요.',choices=[],ans=[],imgs=[],vis=[],notes=[],basis='',exps=[],ai='')]
SG=gl('sg_*.py','SG')   # 섹션별 티야 출제경향 상자(사용자 12/6) – 티야 첫 카드 위에 펼쳐서 보여 줌
_tc={}
for i in items:
  if i['area']!='티야': continue
  c=_tc.setdefault(i['sec'],collections.Counter()); c['n']+=1
  m=re.search(r'📍티야 출처: (.*?) · ',i['meta'])
  for t in set(re.findall(r'\[([^\]]+)\]',m.group(1)) if m else []): c[t]+=1
  if i.get('tyb'): c['티야방']+=1
SGB=gl('sgb_*.py','SGB')   # 짧은 출제경향(사용자 12/8 「너무 길다 – 별표·화살표·티야 확실·탈야 예상 같은 경향만 근거와 짧게」)
SUBJ=gl('subj_*.py','SUBJ')   # 예상 주관식(사용자 12/8)
_sjm={k:[s for s in SG if s.startswith(k)] for k in SUBJ}
print('주관식 섹션',len(SUBJ),'못찾음',[k for k,v in _sjm.items() if len(v)!=1])
SGO={}
for s,g in SG.items():
  c=_tc.get(s,collections.Counter()); g=dict(g)
  g['tags']=['티야 %d문제'%c['n']]+['%s %d'%(t,c[t]) for t in ('STT','필기','강의록★','강의록 빨강','예제','계산','티야방','형성평가 변형') if c[t]]
  if s in SGB: g['brief']=SGB[s]
  sj=[v for k,v in SUBJ.items() if s.startswith(k)]
  if sj: g['subj']=dict(lv=sj[0]['lv'],why=sj[0]['why'],qs=[list(q) for q in sj[0]['qs']])
  SGO[s]=fixall(g)
print('출제경향 상자',len(SGO),'/',len(_tc),'섹션없음',[s for s in SG if s not in _tc],'상자없음',[s for s in _tc if s not in SG],'짧은 경향',sum(1 for s in SGO if 'brief' in SGO[s]),'짧은없음',[s[:12] for s in _tc if s not in SGB])
print(build(items,'손상과 주술기의학 문풀','sonju-app',D+('/test-app.html' if os.environ.get('ONLY') and not os.environ.get('PUB') else '/sonju-app.html'),sg=SGO))
