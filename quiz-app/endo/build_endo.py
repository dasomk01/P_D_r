# 내분비-대사학 문풀 빌드 – 손주술 앱(quiz-app/sonju)과 같은 구조.  python3 build_endo.py → endo-app.html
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
# 🚫 범위외·📖 읽기 카드 판정: audit/oos/*.json = [{"fam"|"k"|"keys", "act":"keep"|"read"|"oos"|"move", "to_code"?, "evidence":"강의록 p.x·STT MM/DD …"}]
RVF={};RVK={}
for _f in sorted(glob.glob(D+'/audit/oos/*.json')):   # 파일 이름순으로 읽어 뒤 파일이 앞 판정을 덮음
  for _e in json.load(open(_f)):
    _ks=[_e['k']] if _e.get('k') else _e.get('keys') or []
    if not _ks: RVF[_e['fam']]=_e; continue
    for _k in _ks: RVK[_k if _k.startswith('en-') else 'en-'+_k]=_e
def rvdec(f,k): return RVK.get(k) or RVF.get(f)
def gll(pat,name):   # {모듈:[튜플]} 을 파일끼리 이어 붙임(같은 모듈 키가 여러 파일에 있어도 안 덮어씀)
  o={}
  for p in sorted(glob.glob(D+'/'+pat)):
    try:
      for k,v in getattr(importlib.import_module(os.path.basename(p)[:-3]),name,{}).items(): o.setdefault(k,[]).extend(v)
    except Exception as e: print('⚠ 읽기 실패(건너뜀)',os.path.basename(p),repr(e)[:120])
  return o
TQ=gll('tq_*.py','TQ')   # 추가 티야(티야방 등) {수업 모듈:[튜플]}
EX2=gl('ex2_*.py','EX2')
EXB=gl('ex2_*.py','EXB')   # 처음부터 1차·2차 둘 다(설명 그대로)
TOP=gl('top_*.py','TOP')   # {키: 최우선 티야 근거}   # {티야키: 2차 시험 범위로 옮긴 근거}
OVR=gl('area_*.py','OVR')   # {티야키:('티야'|'탈야', 근거)}
FQ=gll('fq_*.py','FQ')      # 🤍 형성평가 원문 {수업 모듈:[튜플]}
FIX=gl('fix_choices*.py','FIX')   # 길이로 정답이 티 나지 않게 다시 쓴 선지 {키:[선지5]}
EXP=gl('yexp_*.py','EXP'); CLS=gl('yexp_*.py','CLS'); NICE=gl('yexp_*.py','NICE');
# 📖 읽기 쉬운 「올해 수업 기준」(easy_*.py, 12/20 사용자 요청): 같은 키면 원문 대신 이걸 보여 줌
EZC=gl('easy_*.py','EASY_CLS'); EZE=gl('easy_*.py','EASY_EXP'); EZN=gl('easy_*.py','EASY_NICE')
CLS.update(EZC); NICE.update(EZN)
for _k,_v in EZE.items():
  if _k in EXP: EXP[_k]=dict(EXP[_k],cls=_v)
EZK={_k.replace('en-','',1) if _k.startswith('en-') else _k:_v for _k,_v in gl('easy_*.py','EASY_CARD').items()}   # 카드별·선지별 쉬운 해설(최우선)
XP=gl('xp_*.py','XP'); print('쉬운 해설',len(EZC),len(EZE),len(EZN),'카드별',len(EZK))   # xp_*.py: 카드 해설 다시 쓰기 {키:{basis,exps}}(선지 원래 순서)
TYB=opt('tyb','TYB',{})
TYB.update(gl('tyb2_*.py','TYB'))   # 📌 티야방 2차 탭(12/26)
IMG=gl('yimg_*.py','IMG'); INOTE=gl('yimg_*.py','NOTE')
YX=gl('yx_*.py','X')
RG=gl('yrep_*.py','RG')   # {카드키:같은 문제 이름} – 킹야 계산용
AF=gl('ansfix*.py','F')
# 💬 메모 답: memo_ans_<MMDD>_<HHMM>.py 의 A={카드키(en- 뺀 것):'답'} – 파일 이름(시각)순으로 읽어 같은 카드에 답이 또 달리면 이어 붙임(최신이 아래)
MA={}
for _p in sorted(glob.glob(D+'/memo_ans_*.py')):
  for _k,_v in getattr(importlib.import_module(os.path.basename(_p)[:-3]),'A',{}).items(): MA[_k]=MA[_k]+'\n\n— 추가 답 —\n'+_v if _k in MA else _v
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
P='en-'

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
    d=rvdec(c['f'],P+c['k'])
    if d and (d['act']=='move' or (d['act']=='read' and d.get('to_code'))): c['sec']=d['to_code']
  for c in cards:
    # 킹야 = 같은 문제가 여러 해: yrep_*.py RG={카드키:묶음 안 같은 문제 이름}. 묶음(fam)은 주제 단위(🔁 비슷한 문제 합쳐 보기)로 두고,
    # RG 가 있는 묶음은 같은 이름 카드끼리만 반복 연도를 셈(RG 에 없는 카드는 혼자). RG 가 없는 묶음은 묶음 전체.
    _g=lambda d:RG.get(d['k'],d['k']) if any(x['k'] in RG for x in fam[c['f']]) else '*'
    allys=[y for d in fam[c['f']] if _g(d)==_g(c) for y in d['ys']]
    rep=len({y.split()[0] for y in allys})
    k=c['k']; p=c.get('par'); pk=p['k'] if p else None
    if pk: PARENT[k]=pk
    notes=list(dict.fromkeys(c['notes']))
    if p: notes=['✂️ '+p['ys'][0]+' 문제와 글자가 조금 달라 따로 채점하는 카드: '+diffnote(p,c)]+notes
    if len(c['ys'])>1: notes=['같은 문제(문제·선지 거의 동일): '+' · '.join(c['ys'][1:])]+notes
    if c['excl']: notes=notes+['학습지 정답 그대로는 채점하지 않고, 확인되면 반영할게요.']
    tb=TYB.get(k) or (TYB.get(pk) if pk else None) or TYB.get('fam:'+c['f']);ex=EXP.get(k) or (EXP.get(pk,{}) if pk else {});cls=ex.get('cls') or CLS.get(c['f'])
    parts=['📌 티야방('+tb[0]+'): '+tb[1]] if tb else []
    nice=NICE.get(k) or (NICE.get(pk) if pk else None)
    ezk=EZK.get(k)   # 선지가 카드마다 달라 부모 것으로 대신하지 않음
    if ezk: parts.append('🎓 올해 수업 기준 (선지별)\n'+ezk.strip())
    elif nice: parts.append('🎓 올해 수업 기준 해설\n'+nice)
    elif cls: parts.append('🎓 올해 수업 기준: '+cls)
    parts.append('📚 학습지 해설: '+ex['wb'] if ex.get('wb') else '📚 학습지 해설 요약: '+c['basis'])
    sec,prof=secof(c['sec'])
    cn=cfnote(c['cf'],prof)
    if cn: notes=[cn]+notes
    out[c['sec']].append(dict(k=P+k,fam=c['f'],area='야마',prof=prof,sec=sec,meta='근거: '+YSRC[c['sec']],tyb=bool(tb),
      year=c['ys'][0],type='객' if c['ch'] else '주',rep=rep,repyears=' · '.join(y for y in allys if y!=c['ys'][0]) if rep>1 else '',
      stem=c['stem'],choices=c['ch'],ans=c['ans'],excl=c['excl'],imgs=imgs(k) or (imgs(pk) if pk else []),vis=[],notes=notes,basis='\n\n'.join(parts),exps=([e[0]+TAG[e[1]] for e in XP[k]['exps']] if k in XP and len(XP[k].get('exps',[]))==len(c['ch']) else None) or yexps(c) or (yexps(p) if p and len(p['ch'])==len(c['ch']) else []),ai='',ymod=c['m']))
  return out

Y=yama()
items=[];errs=[]
def heart(stem,src):   # 🤍 수업에서 개별로 보여준 문제 · 💜 통합 형성평가(한 번에 본 것) · 둘 다면 🤍💜
  if stem.startswith(('🤍','💜')): return stem
  if '통합 형성평가' in src and ('에도 같은 문제' in src or '다시 나옴' in src): return '🤍💜형성평가 '+stem
  if '통합 형성평가' in src: return '💜통합 형성평가 '+stem
  return '🤍형성평가 '+stem
def tiya(m):
  M=importlib.import_module(m); sec,prof=M.SEC
  for t in M.Q+TQ.get(m,[])+FQ.get(m,[]):
    area,k,stem,ch,ans,basis,exps,src=t[:8]; qn=list(t[8]) if len(t)>8 else []
    ch=FIX.get(k,ch)
    if k in XP:
      _x=XP[k]; basis=_x.get('basis',basis)
      if 'exps' in _x and len(_x['exps'])==len(exps): exps=_x['exps']
      elif 'exps' in _x: errs.append((k,'XP exps 길이'))
    if area=='형성평가' and not ch:   # 🤍 주관식 형성평가 원문(선지 [] · 정답 0 – 해설 첫머리에 정답, 자가 채점)
      if exps or ans: errs.append((k,'주관식',len(exps),ans))
      tb=TYB.get(k)   # 📌 티야방 연결(수업 예제가 형성평가로 옮겨 온 경우)
      if tb and tb[1]: basis='📌 티야방('+tb[0]+'): '+tb[1]+'\n\n'+basis
      items.append(dict(k=P+k,area=area,prof=M.SEC[1],sec=sec,fv=k.startswith('fv-'),meta=('📌티야방 · ' if tb else '')+'근거: '+src,tyb=bool(tb),year='',type='주',rep=1,
        stem=heart(stem,src),choices=[],ans=[],imgs=imgs(k),vis=[],notes=qn,basis=basis,exps=[],ai=''))
      continue
    r=random.Random(int(hashlib.md5(k.encode()).hexdigest(),16)); idx=list(range(len(ch)))
    if area=='형성평가': stem=heart(stem,src)
    if '원문' not in src: r.shuffle(idx)   # 형성평가 원문은 선지 순서 그대로
    ch=[ch[i] for i in idx]; exps=[exps[i] for i in idx]
    ans=idx.index(ans-1)+1 if isinstance(ans,int) and 1<=ans<=len(idx) else 0
    if not (len(ch)==5 or '원문' in src and len(ch) in (4,5)) or len(exps)!=len(ch) or not 1<=ans<=len(ch): errs.append((k,len(ch),len(exps),ans))
    tb=TYB.get(k)
    if not tb and src.startswith('티야방'): tb=(src.split()[1],'')
    if tb and tb[1]: basis='📌 티야방('+tb[0]+'): '+tb[1]+'\n\n'+basis
    topic=area if area not in ('티야','형성평가','탈야','PAMA') else ''
    if k in OVR: area=OVR[k][0]   # area_*.py: 티야(교수님이 강조한 것) / 탈야(강조 안 한 나머지 강의록) 판정
    if area not in ('형성평가','PAMA') and (src.startswith('티야방') or k in TYB): area='티야'   # 티야방에 나온 건 모두 티야
    if area not in ('형성평가','탈야','PAMA'): area='티야'   # PAMA = PACIFIC 강의록 안 문제(12/23 사용자, 김민선)   # 영역은 티야·탈야·야마·형성평가뿐. 소주제는 근거 줄 앞에 표시
    fv=k.startswith('fv-')   # 🤍 형성평가 변형
    items.append(dict(k=P+k,area=area,prof=prof,sec=sec,fv=fv,meta=('📍티야 출처: '+OVR[k][1]+' · ' if area=='티야' and k in OVR and not tb else '')+('📌티야방 · ' if tb else '')+(topic+' · ' if topic else '')+'근거: '+src,tyb=bool(tb),
      year='',type='객',rep=1,stem=stem,choices=ch,ans=[ans],imgs=imgs(k),vis=[],notes=qn,basis=basis,exps=exps,ai=''))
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
# 🚫 범위외 / 📖 읽기 카드 – audit/oos/*.json 판정(근거 evidence 를 카드에 그대로 보여 줌)
for i in items:
  if i['area']!='야마': continue
  d=rvdec(i.get('fam'),i['k'])
  if not d: continue
  a=d['act']; _ev=d.get('evidence','')
  if a in ('keep','move'): i['notes']=list(i['notes'])+['✅ 범위 안 – 올해 수업에서 다룸: '+_ev]
  elif a=='read': i['rd']=True; i['notes']=list(i['notes'])+['📖 읽기 카드 – 선지 일부만 올해 수업에 나와 풀지 않고 정답·해설만 보고 넘어가요: '+_ev]
  elif a=='oos': i['rd']=True; i['oos']=True; i['notes']=list(i['notes'])+['🚫 범위 외 – 올해 수업(강의록·STT)에서 다루지 않은 내용: '+_ev+' 「범위외 빼기」로 숨길 수 있어요.']
print('범위외', sum(1 for i in items if i.get('oos')), '장 · 읽기카드', sum(1 for i in items if i.get('rd')), '· 판정 묶음',len(RVF),'카드',len(RVK))
from terms import fixall   # STT 음차어 → 한글(영어) (사용자 12/6)
for i in items:
  for f in ('meta','basis','notes','exps')+(('stem','choices') if i['area']!='야마' else ()): i[f]=fixall(i[f])
# ✂ 티야 정리: audit/trim/drop*.json [{k, why}] 의 키를 뺀다(사유 기록).
DROP={e['k']:e.get('why','') for f in sorted(glob.glob(D+'/audit/trim/drop*.json')) for e in json.load(open(f))}
_nb=len(items); items=[i for i in items if not (i['area'] in ('티야','탈야') and i['k'][len(P):] in DROP)]
print('티야 정리', _nb-len(items), '/', len(DROP))
keys=[i['k'] for i in items]; dup=[k for k,c in collections.Counter(keys).items() if c>1]
lost=[s for s in Y if s not in YSEC and s not in PRE]
print(len(items),collections.Counter(i['area'] for i in items),'errs',errs,'dup',dup,'구역누락',lost)
ym=[i for i in items if i['area']=='야마']
print('야마',len(ym),'킹야(2회)',sum(i['rep']==2 for i in ym),'킹킹야(3회+)',sum(i['rep']>=3 for i in ym),'확인필요',len([i for i in ym if i.get('excl')]))
ny=[i for i in items if i['area'] not in ('야마','형성평가') and i['ans']]
print('정답위치',sorted(collections.Counter(i['ans'][0] for i in ny).items()))
long=[i['k'] for i in ny if len(i['ans'])==1 and len(i['choices'][i['ans'][0]-1])>1.6*max(len(c) for j,c in enumerate(i['choices']) if j!=i['ans'][0]-1)]
print('answer-much-longer',len(long),long)
print('야마 선지별 해설',sum(bool(i['exps']) for i in ym if i['choices']),'/',sum(1 for i in ym if i['choices']))
STEMX=gl('stemfix_*.py','STEMX')   # {카드키(en- 뺀 것): 새 문제 글} – 흐린 그림 등 보완(사용자 메모)
for i in items:
  if i['k'][len(P):] in STEMX: i['stem']=STEMX[i['k'][len(P):]]
print('문제 글 보완',sum(1 for i in items if i['k'][len(P):] in STEMX),'/',len(STEMX))
noimg=[i['k'] for i in items if not i['imgs'] and any('그림 문항' in n for n in i['notes'])]
print('그림',sum(bool(i['imgs']) for i in items),'주관식',len([i for i in ym if not i['choices']]),'IMG키없음',[k for k in IMG if P+k not in keys and k not in DROP],'그림문항인데그림없음',noimg)
for i in items:
  if i['area']=='형성평가': i['fh']=True
print('메모 답',sum(any(n.startswith('💬 메모 답') for n in i['notes']) for i in items),'/',len(MA),'키없음',[k for k in MA if P+k not in keys])
print('형성평가',sum(bool(i.get('fh')) for i in items),'형성평가 변형',sum(bool(i.get('fv')) for i in items))
# 시험 범위(티야방 진도표 12/13 사용자 확인): 1차 12/21 = 12/11–12/18 수업, 2차 12/29 = 12/22–12/28 수업. 섹션명 앞 「MM/DD」로 판정.
EXAMS=[(1,'1211','1218'),(2,'1222','1228')]
noex=set()
for i in items:
  m=re.match(r'(\d\d)/(\d\d)',i.get('sec',''))
  d=m.group(1)+m.group(2) if m else ''
  i['ex']=next((n for n,a,b in EXAMS if a<=d<=b),0)
  if not i['ex']: noex.add(i.get('sec',''))
  kk=i['k'][3:] if i['k'].startswith('en-') else i['k']
  if kk in EX2:   # ex2_*.py: 1차 수업에서 나왔지만 교수님이 「2차 시험/다음 주」라고 한 것 → 2차 시험 범위로
    i['ex']=12;i['meta']='📅 1차·2차 둘 다 – 교수님은 2차라고 했지만 혹시 몰라 1차에도 넣음: '+EX2[kk]+(' · '+i['meta'] if i.get('meta') else '')
  if kk in EXB:
    i['ex']=12;i['meta']='📅 1차·2차 둘 다 – '+EXB[kk]+(' · '+i['meta'] if i.get('meta') else '')
  if kk in TOP:   # top_*.py: 교수님이 수업 끝에 자기 시험 범위를 짚은 것 → ⭐ 최우선 티야
    i['top']=True
    if i['area']=='탈야': i['area']='티야'
    i['meta']='⭐ 최우선 티야 – '+TOP[kk]+(' · '+i['meta'] if i.get('meta') else '')
print('시험 범위',collections.Counter(i['ex'] for i in items),'범위없는 섹션',sorted(noex))
if os.environ.get('DUMP'): json.dump(items,open(os.environ['DUMP'],'w'),ensure_ascii=False)
if not items:   # 빈 앱: 안내 카드 하나
  items=[dict(k=P+'hello',area='안내',prof='',sec='시작',meta='',year='',type='주',rep=1,stem='내분비-대사학 문풀 앱이 준비됐어요. 수업(12/14–12/29) 자료가 Somed에 올라오는 대로 티야·탈야(수업)·형성평가를 채우고, 학습지가 올라오면 야마(기출)를 채워 갈게요. 시험 12/30.',choices=[],ans=[],imgs=[],vis=[],notes=[],basis='',exps=[],ai='')]
SG=gl('sg_*.py','SG')   # 📈 섹션별 출제경향 상자 – 섹션 첫 카드 위에 보여 줌
_tc={}
for i in items:
  if i['area']!='티야': continue
  c=_tc.setdefault(i['sec'],collections.Counter()); c['n']+=1
  m=re.search(r'📍티야 출처: (.*?) · ',i['meta'])
  for t in set(re.findall(r'\[([^\]]+)\]',m.group(1)) if m else []): c[t]+=1
  if i.get('tyb'): c['티야방']+=1
SGB=gl('sgb_*.py','SGB')   # 짧은 출제경향(4–5줄, 근거와 함께)
SUBJ=gl('subj_*.py','SUBJ')   # 예상 주관식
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
print(build(items,'내분비-대사학 문풀','endo-app',D+('/test-app.html' if os.environ.get('ONLY') and not os.environ.get('PUB') else '/endo-app.html'),sg=SGO))
# 다른 세션이 아티팩트에 직접 올린 변경(git 밖) 보존: audit/live/*.json = {cards:{키:최종 카드}, sg:{섹션:상자}, sgdel:[옛 섹션]} → 완성 HTML에 덮어씀
_LV=sorted(glob.glob(D+'/audit/live/*.json'))
if _LV and not os.environ.get('ONLY') and not os.environ.get('NOLIVE'):
  _p=D+'/endo-app.html'; _h=open(_p).read()
  _m=re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)',_h,re.S); _Q=json.loads(_m.group(2))
  _g=re.search(r'(<script id="sgdata"[^>]*>)(.*?)(</script>)',_h,re.S); _G=json.loads(_g.group(2))
  _n=0
  for _f in _LV:
    _o=json.load(open(_f))
    for _i,_q in enumerate(_Q):
      if _q['k'] in _o.get('cards',{}):   # 메모 답(💬)은 지금 빌드 것으로(live 카드가 옛 메모 답을 들고 있어도 최신 답이 보이게)
        _lv=dict(_o['cards'][_q['k']],ex=_q.get('ex',0)); _mm=[x for x in _q.get('notes',[]) if x.startswith('💬 메모 답')]
        _lv['notes']=[x for x in _lv.get('notes',[]) if not x.startswith('💬 메모 답')]+_mm; _rb=re.compile(r'🎓 올해 수업 기준.*?(?=\n\n📚 학습지 해설|\Z)',re.S)   # 🎓 칸은 지금 빌드 것(쉬운 해설)으로
        _nb=_rb.search(_q.get('basis','')); _ob=_rb.search(_lv.get('basis',''))
        if _nb and _ob and (_q['k'][3:] in EZK or _q['k'][3:] in EZE or _q['k'][3:] in EZN or _q.get('fam') in EZC): _lv['basis']=_lv['basis'][:_ob.start()]+_nb.group(0)+_lv['basis'][_ob.end():]
        _Q[_i]=_lv; _n+=1
    for _i,_q in enumerate(_Q):   # 옛 섹션 이름에 새로 들어온 카드도 합친 섹션으로
      if _q['sec'] in _o.get('secmap',{}): _Q[_i]=dict(_q,sec=_o['secmap'][_q['sec']])
    for _s in _o.get('sgdel',[]): _G.pop(_s,None)
    _G.update(_o.get('sg',{}))
    if _o.get('order'):   # 카드 순서도 그쪽 순서대로(새 카드는 빌드 순서상 바로 앞 카드 뒤에)
      _pos={k:i for i,k in enumerate(_o['order'])}; _last=-1; _key={}
      for _i,_q in enumerate(_Q):
        if _q['k'] in _pos: _last=_pos[_q['k']]; _key[_q['k']]=(_last,0)
        else: _key[_q['k']]=(_last,_i+1)
      _Q.sort(key=lambda q:_key[q['k']])
  _so={}   # 섹션 순서는 빌드(수업) 순서대로 – live 순서 때문에 옮긴 카드 섹션이 앞에 끼지 않게
  for _q in json.loads(_m.group(2)): _so.setdefault(_o.get('secmap',{}).get(_q['sec'],_q['sec']),len(_so))
  _Q=[q for _,q in sorted(enumerate(_Q),key=lambda t:(_so.get(t[1]['sec'],9e9),t[0]))]
  _G={k:_G[k] for k in sorted(_G,key=lambda s:[i for i,q in enumerate(_Q) if q['sec']==s][:1] or [9e9])}
  _js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
  _h=_h[:_m.start(2)]+_js(_Q)+_h[_m.end(2):]
  _g=re.search(r'(<script id="sgdata"[^>]*>)(.*?)(</script>)',_h,re.S)
  _h=_h[:_g.start(2)]+_js(_G)+_h[_g.end(2):]
  open(_p,'w').write(_h); print('live 덮어쓰기',_n,'카드')
# 🔁 chg_*.py {키:설명}: 바뀐 문제 표시(live 덮어쓰기 뒤에 붙임) → 앱 「🔁 박지현·진흥용 변경」 버튼
CHG=gl('chg_*.py','CHG'); YH6=gl('yh6_*.py','YH6'); import yh6_1220 as _yh; IMGRD=_yh.IMGRD
_p=D+('/test-app.html' if os.environ.get('ONLY') and not os.environ.get('PUB') else '/endo-app.html'); _h=open(_p).read()
_m=re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)',_h,re.S); _Q=json.loads(_m.group(2)); _n=0
for _q in _Q:
  if _q.get('prof')=='진흥용' and '당뇨' in _q.get('sec','') and _q.get('area')=='야마': _q['fl']=dict(_q.get('fl') or {},nost=1)   # 진흥용 당뇨 야마만 정답률에서 뺌(12/19 사용자)
  if _q.get('area')=='야마' and _q.get('basis'):   # 「 / 」 나열은 줄바꿈으로(12/19 사용자: 슬래시는 줄글 같아 안 읽힘)
    _q['basis']='\n\n'.join(('\n• '.join(_p2.split(' / ')) if _p2.startswith(('📌','📚')) else _p2) for _p2 in _q['basis'].split('\n\n'))
  if _q.get('area')=='야마' and _q.get('prof')=='윤현조' and _q.get('fam') in YH6:   # 🎯 윤현조 티야 6문제 관련 기출(12/20 사용자)
    _q['fl']=dict(_q.get('fl') or {},yh6=1); _q['notes']=['🎯 윤현조 티야 '+YH6[_q['fam']]+' – STT 12/16 6교시 20:17–24:15 「시험 문제 알려드릴게요」']+[n for n in _q.get('notes',[]) if not n.startswith('🎯 윤현조 티야')]
  if _q.get('area')=='야마' and _q.get('fam') in IMGRD:
    _q['fl']=dict(_q.get('fl') or {},rd=1); _q['notes']=['📖 영상의학 문제(학습지 「내분비 영상의학」 단원 – 정경호·황승배 교수님 출제, 올해 영상의학 수업은 아직) – 풀지 말고 정답·해설만 보고 넘어가요']+[n for n in _q.get('notes',[]) if not n.startswith('📖 영상의학 문제')]
  _kk=_q['k'][3:] if _q['k'].startswith('en-') else _q['k']
  if _kk in CHG:
    _q['fl']=dict(_q.get('fl') or {},chg=1); _q['notes']=['🔁 12/19 변경 – '+CHG[_kk]]+[n for n in _q.get('notes',[]) if not n.startswith('🔁 12/19 변경')]; _n+=1
_h=_h[:_m.start(2)]+json.dumps(_Q,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+_h[_m.end(2):]
open(_p,'w').write(_h); print('📖 영상의학 고정',sum(1 for q in _Q if q.get('fam') in IMGRD and q.get('area')=='야마'),'· 🎯 윤현조 티야 기출',sum(1 for q in _Q if (q.get('fl') or {}).get('yh6')),'· 🔁 변경 표시',_n,'/',len(CHG),'· 정답률 제외(진흥용 당뇨)',sum(1 for q in _Q if (q.get('fl') or {}).get('nost')))
