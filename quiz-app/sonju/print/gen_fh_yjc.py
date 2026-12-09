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
Q=[];n=0
for s_,its in secs:
    Q.append(f'<h2>{E(s_)}</h2>')
    for i in its:
        n+=1
        img=''.join(f'<img src="{u}">' for u in i['imgs'])
        ex=list(i.get('exps') or [])+['']*8
        ch=''.join(f'<li class="{"ok" if j+1 in i["ans"] else ""}">{C[j]} {E(c)}'+(f' <span class="e">– {E(str(ex[j]))}</span>' if ex[j] else '')+'</li>' for j,c in enumerate(i['choices']))
        ans=', '.join(C[a-1] for a in i['ans'])
        Q.append(f'<div class="q"><b>{n}.</b> {stem(i)}{img}<ul>{ch}</ul><div class="b"><b>정답 {ans}</b> · {E(i["basis"] or "")}</div></div>')
css='''@page{size:A4;margin:9mm 9mm}body{font-family:"Noto Sans CJK KR",sans-serif;font-size:8.3pt;line-height:1.32;color:#111;column-count:2;column-gap:7mm;column-rule:1px solid #ddd}
h1{font-size:13pt;margin:0 0 2px;column-span:all}.sub{color:#666;font-size:7.5pt;column-span:all;margin-bottom:4px}
h2{font-size:9.5pt;border-bottom:1.5px solid #333;margin:6px 0 4px;padding-bottom:1px}
.q{break-inside:avoid;margin:0 0 7px}.q ul{list-style:none;padding-left:8px;margin:2px 0}.q li{margin:0}
.e{color:#555;font-size:7.4pt}.ok{font-weight:700;color:#0a5}.ok .e{color:#0a5;font-weight:400}
.b{font-size:7.4pt;color:#333;background:#f4f4f4;padding:2px 4px;border-radius:3px}img{max-width:100%;display:block;margin:3px 0}'''
out=f'<!doctype html><meta charset="utf-8"><title>윤재철 형성평가</title><style>{css}</style><h1>윤재철 교수님 형성평가 모음 ({n}문제)</h1><div class="sub">초록 굵은 글씨 = 정답 · 선지 옆 = 선지 해설 · 회색 상자 = 근거 · 💜=12/2 형성평가 원문 번호</div>'+''.join(Q)
open('print/윤재철_형성평가.html','w').write(out);print(n)
