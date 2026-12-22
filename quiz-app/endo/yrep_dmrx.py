# 당뇨병의 관리 야마: 묶음(dmrx-…)은 주제 단위 – 킹야(같은 문제 반복)는 아래 같은 문제끼리만 셈. 없는 카드는 혼자.
# 카드키는 build_endo.yama() 와 같은 규칙으로 만듦(같은 묶음·같은 해가 또 나오면 뒤에 -번호).
import y_dmrx as _y
_G={
 ('dmrx-mon',2025,'객36(2차)'):'mon-stmt',('dmrx-mon',2022,'객10'):'mon-stmt',('dmrx-mon',2021,'객10'):'mon-stmt',
 ('dmrx-mon',2025,'객35(2차)'):'cgm-target',
 ('dmrx-mon',2023,'객15'):'cgm-case',('dmrx-mon',2018,'객24'):'cgm-case',
 ('dmrx-hf',2025,'객37(2차)'):'tzd-avoid',('dmrx-hf',2023,'객16'):'tzd-avoid',('dmrx-hf',2018,'객21'):'tzd-avoid',
 ('dmrx-hf',2022,'객13'):'hf-best',('dmrx-hf',2019,'객16'):'hf-best',
 ('dmrx-drug',2020,'객11'):'secretagogue',('dmrx-drug',2013,'객45'):'secretagogue',
 ('dmrx-ins',2021,'객11'):'fatty-acid',('dmrx-ins',2013,'주60'):'fatty-acid',
 ('dmrx-life',2020,'객12'):'ex-t1',('dmrx-life',2018,'객23'):'ex-t1',('dmrx-life',2015,'객34'):'ex-t1',('dmrx-life',2012,'객41'):'ex-t1',('dmrx-life',2019,'객14'):'ex-t1',
}
RG={};_seen=set()
for _t in _y.Y:
  _f,_yr,_n=_t[1],_t[2],_t[3]
  if _t[4] is None and _t[6] is None: continue
  _k='y-%s-%d'%(_f,_yr)
  if _k in _seen: _k+='-'+_n
  _seen.add(_k)
  RG[_k]=_G.get((_f,_yr,_n),_k)
