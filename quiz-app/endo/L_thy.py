# 12/15 진흥용 · 갑상선 야마(학습지 「갑상선」 253–315쪽, 129문제) – 올해 강의록 내용에 맞춰 교시별로 나눔(SPEC 「학습지 목차 ≠ 올해 강의」).
#   thy_gen = 1교시 「갑상선질환총론 및 기능평가」(q11_thyf) / thy_hyp = 3교시 「갑상선기능항진증 원인 및 증상」(q13_hyper)
#   thy_tx  = 항진증 진단·치료 – 12/16 2교시 범위지만 3교시 STT 15:55–40:58 에서 같이 수업(티야방 「수요일 2교시 내용을 함께」) → q13_hyper.
#   갑상선염·기타(thy_itis·thy_other) 36문제는 y_thy_later.py(아직 안 배움) – YMODS 에 넣지 않음.
from lessons import W
ORDER = '1215-9'
MOD = None
YMODS = ['y_thy']
YSEC = {'thy_gen': 'q11_thyf', 'thy_hyp': 'q13_hyper', 'thy_tx': 'q13_hyper'}
YSRC = {k: W+'「갑상선」 253–315쪽' for k in ('thy_gen', 'thy_hyp', 'thy_tx')}
PRE = {}
PREFAM = {}
