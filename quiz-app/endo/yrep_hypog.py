# 저혈당 야마: 묶음(hypog-…)은 주제 단위 – 킹야(같은 문제 반복)는 아래 같은 문제끼리만 셈.
# 카드키는 build_endo.yama() 와 같은 규칙으로 만듦(같은 묶음·같은 해가 또 나오면 뒤에 -번호).
import y_hypog as _y
_G={
 ('hypog-lab',2025,'객34'):'insulinoma-cause',('hypog-lab',2021,'객14'):'insulinoma-cause',('hypog-lab',2018,'객25'):'insulinoma-cause',
 ('hypog-lab',2020,'객14'):'su-antibody',('hypog-lab',2023,'객12'):'least-related',
 ('hypog-haaf',2022,'객14'):'unaware-case',('hypog-haaf',2018,'객26'):'unaware-case',
 ('hypog-haaf',2019,'객18'):'unaware-mgmt',
 ('hypog-haaf',2014,'객8'):'haaf-stmt',('hypog-haaf',2013,'객35'):'haaf-stmt',('hypog-haaf',2012,'객19'):'haaf-stmt',
 ('hypog-haaf',2016,'객46'):'hypo-stmt16',('hypog-haaf',2014,'객13'):'hypo-stmt14',
 ('hypog-cause',2016,'객47'):'cause-stmt',('hypog-cause',2015,'객52'):'cause-stmt',
 ('hypog-cause',2012,'객20'):'drug-state',('hypog-cause',2011,'객76'):'multi',
 ('hypog-tx',2025,'객33'):'tx-t1',('hypog-tx',2023,'객13'):'tx-su',
 ('hypog-glucagon',2013,'객42'):'glu-stmt',('hypog-glucagon',2013,'객43'):'glu-use',
 ('hypog-def',2015,'객45'):'t1-defense',('hypog-def',2012,'객29'):'first',('hypog-def',2014,'주1'):'signal',('hypog-def',2011,'주81'):'third',
 ('hypog-sx',2015,'객46'):'cholinergic',('hypog-sx',2011,'객58'):'neuroglyco',
}
RG={};_seen=set()
for _t in _y.Y:
  _f,_yr,_n=_t[1],_t[2],_t[3]
  if _t[4] is None and _t[6] is None: continue
  _k='y-%s-%d'%(_f,_yr)
  if _k in _seen: _k+='-'+_n
  _seen.add(_k)
  if (_f,_yr,_n) in _G: RG[_k]=_G[(_f,_yr,_n)]
