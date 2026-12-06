# 티야방 사진(tq_tyb.py tb-01..14) – 섹션 출제경향 상자에 덧붙임(sg_c 뒤에 읽혀 tyb만 채움)
import sg_c
_g=sg_c.SG
SG={}
for k,v in _g.items():
  if k.startswith('11/27 · 두부외상'):
    SG[k]=dict(v,tyb=['티야방 사진 = 박정수 슬라이드 – 「수술 판단 기준 | 수치를 정확히 구분」(EDH 30 cc·SDH 10 mm·MLS 5 mm)','「EDH vs Acute SDH」 비교 슬라이드','「Motor grade ≠ GCS motor」 · 「Case 1」 25세 GCS 12 · 「왜 뇌는 외상에 취약한가?」'])
  if k.startswith('11/27 · 흉부 손상'):
    SG[k]=dict(v,tyb=['티야방 사진 = 김태윤 수업 Quiz 1 「흉관 삽입 시 손상 주의 구조」(늑간 신경·혈관 → 늑골 위쪽)','Quiz 3 「다음 환자를 문진해보세요」 80대 경미 낙상 + 혈흉 → 항응고제 복용 확인'])
