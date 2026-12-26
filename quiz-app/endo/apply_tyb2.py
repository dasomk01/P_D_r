# 2차 티야 재판정(12/26, 티야방 2차 탭+STT) – audit/tyb2/out_<C>.json 을 area_zz_tyb2.py OVR 로 모음(area_* 뒤에 읽혀 덮어씀)
import json,glob,os
D=os.path.dirname(os.path.abspath(__file__))
O={}
for p in sorted(glob.glob(D+'/audit/tyb2/out_*.json')):
  for e in json.load(open(p)):
    if e.get('v') in ('티야','탈야'): O[e['k']]=(e['v'],e.get('reason') or e.get('why',''))
for p in sorted(glob.glob(D+'/audit/tyb2/rep_*.json'))+sorted(glob.glob(D+'/audit/tyb2/sty_*.json')):   # sty = 1차 출제 스타일(audit/style1.md)로 올린 것   # 「대표」 = 티야 신호(12/26 사용자)
  for e in json.load(open(p)): O[e['k']]=('티야',e['reason'])
open(D+'/area_zz_tyb2.py','w').write('# 자동 생성(tyb2_apply.py) – 2차 티야 재판정\nOVR='+repr(O)+'\n')
print(len(O))
