# 윤재철 형성평가 모음집 → print/윤재철_형성평가.html (DUMP json 경로를 인자로)
import json,sys,html,re
it=json.load(open(sys.argv[1]))
X=[i for i in it if i['area']=='형성평가' and i['prof']=='윤재철']
def sk(i):
    m=re.match(r'(\d+)/(\d+)',i['sec']);return (int(m[1]),int(m[2]))
secs=[]
for i in sorted(X,key=sk):
    if not secs or secs[-1][0]!=i['sec']: secs.append((i['sec'],[]))
    secs[-1][1].append(i)
E=html.escape; C='①②③④⑤⑥⑦⑧'
def stem(i): return E(re.sub(r'^[💜🤍]형성평가\s*(\d+\.\s*)?','',i['stem']))
Q=[];A=[];n=0
for s,its in secs:
    Q.append(f'<h2>{E(s)}</h2>');A.append(f'<h2>{E(s)}</h2>')
    for i in its:
        n+=1
        img=''.join(f'<img src="{u}">' for u in i['imgs'])
        ch=''.join(f'<li>{C[j]} {E(c)}</li>' for j,c in enumerate(i['choices']))
        Q.append(f'<div class="q"><b>{n}.</b> {stem(i)}{img}<ul>{ch}</ul></div>')
        ans=', '.join(C[a-1] for a in i['ans'])
        ex=''.join(f'<li>{C[j]} {E(str(e))}</li>' for j,e in enumerate(i.get('exps') or []) if e)
        A.append(f'<div class="a"><b>{n}. 정답 {ans}</b><p>{E(i["basis"] or "")}</p><ul>{ex}</ul></div>')
css='''@page{size:A4;margin:14mm 13mm}body{font-family:"Noto Sans CJK KR",sans-serif;font-size:10.5pt;line-height:1.5;color:#111}
h1{font-size:17pt;margin:0 0 4px}h2{font-size:12pt;border-bottom:2px solid #333;margin:16px 0 8px;padding-bottom:2px}
.q,.a{break-inside:avoid;margin:0 0 12px}.q ul,.a ul{list-style:none;padding-left:14px;margin:4px 0}.a p{margin:3px 0;color:#333;font-size:9.5pt}.a li{font-size:9.5pt;color:#444}
img{max-width:70%;display:block;margin:6px 0}.sub{color:#666;font-size:9pt}.pb{break-before:page}'''
out=f'<!doctype html><meta charset="utf-8"><title>윤재철 형성평가</title><style>{css}</style><h1>윤재철 교수님 형성평가 모음 ({n}문제)</h1><div class="sub">손상과 주술기의학 · 외상학총론 · 익수/질식 · 중독 · 중증외상 관리 · 💜=12/2 형성평가 원문 번호</div>'+''.join(Q)+'<h1 class="pb">정답 · 해설</h1>'+''.join(A)
open('print/윤재철_형성평가.html','w').write(out);print(n)
