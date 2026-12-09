# 정태오 R형(모두 고르기) 변형 – 사용자 12/9 「교수님이 M형도 좀 낸다네 … 정태오 같애 변형문제 많이」 → 전부 티야
import glob, importlib, os
OVR = {}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tq_rx_*.py'))):
  for _m, _L in importlib.import_module(os.path.basename(_f)[:-3]).TQ.items():
    for _t in _L: OVR[_t[1]] = ('티야', '[R형 변형] 정태오 「모두 고르기」 대비(사용자 12/9 – 교수님이 M형도 낸다고 함)')
