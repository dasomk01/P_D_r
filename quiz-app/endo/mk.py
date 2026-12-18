import json,re,sys
import os
D=os.path.dirname(os.path.abspath(__file__))
def build(items,title,appkey,out,sg=None):
  Q=[]
  for o in items:
    notes=[n for n in o.get('notes',[]) if not n.startswith('🔁 원래 주관식')] if o.get('area')!='야마' else o.get('notes',[])
    warn=[n for n in notes if n.startswith('⚠')]
    if o.get('excl'): notes=notes+['복원 불완전·확인 필요 문항이라 정답 자동 채점은 하지 않아요.']
    fl=dict(warn=bool(warn or o.get('excl')),chk=bool(o.get('ai') or any('정답' in n for n in warn)),
      inc=bool(o.get('excl') or any('복원' in n for n in warn)),ydiff=any(('연도' in n or '년도' in n) and '선지' in n for n in notes),
      oos=bool(o.get('oos')),tyb=bool(o.get('tyb')),fh=bool(o.get('fh')),ks=bool(o.get('ks')),cg=bool(o.get('cg')),fv=bool(o.get('fv')),rd=bool(o.get('rd')),jy4=bool(o.get('jy4')),top=bool(o.get('top')))
    meta=re.sub(r'^👑+ 킹+야 · \d+회 \([^)]*\)','',o.get('meta',''))
    Q.append(dict(ex=o.get('ex',0),k=o.get('k') or o['id'],fam=o.get('fam',''),area=o['area'],prof=o.get('prof',''),sec=o.get('sec',''),meta=meta,year=o.get('year',''),
      type=o.get('type','객'),rep=o.get('rep',1),repyears=o.get('repyears',''),stem=o['stem'],choices=o['choices'],
      ans=[] if o.get('excl') else o.get('ans',[]),imgs=o.get('imgs',[]),vis=o.get('vis',[]),notes=notes,basis=o.get('basis',''),
      exps=o.get('exps',[]),ai=o.get('ai',''),pick=(len(o.get('ans',[])) if len(o.get('ans',[]))>1 else 0),pc=(1 if re.search(r'지시하는 수만큼|\d\s*(가지|개)\)?|\((두|세) 가지\)',o['stem']) else 0),fl={k:1 for k,v in fl.items() if v}))
  IM=[];ix={}   # 같은 그림은 한 번만 넣고 카드에는 번호(#n)만
  for q in Q:
    r=[]
    for s in q['imgs']:
      if s.startswith('data:'):
        if s not in ix: ix[s]=len(IM); IM.append(s)
        s='#%d'%ix[s]
      r.append(s)
    q['imgs']=r
  t=open(D+'/app.html',encoding='utf-8').read()
  data=json.dumps(Q,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
  t=t.replace('__TITLE__',title).replace('__APPKEY__',appkey).replace('__DATA__',data).replace('__IMGS__',json.dumps(IM,separators=(',',':'))).replace('__SG__',json.dumps(sg or {},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')).replace('__BUILD__',__import__('datetime').datetime.now(__import__('datetime').timezone(__import__('datetime').timedelta(hours=9))).strftime('%m/%d %H:%M'))
  open(out,'w',encoding='utf-8').write(t); return len(Q),len(t.encode())
if __name__=='__main__':
  it=json.load(open(D+'/neuro_items.json'))
  print(build(it,'신경학 야마','neuro2',D+'/test_neuro.html'))
