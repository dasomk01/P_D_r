# 12/16 4교시 박지현 · 뇌하수체 선종 (이어서) – 08번 강의록 p.41–54(쿠싱병·비기능선종·TSH 선종·공격성 선종)를 4교시 01:21–31:37 에 강의.
# q07_ade(12/14)는 그대로 두고 이 부분만 새 섹션. 야마: y_ant 의 ant-cush 7문항·ant-tsh 1문항을 audit/oos/ade2.json(keys, act move → ant_ade2)으로 여기 붙임.
from lessons import W
ORDER = '1216-4a'
MOD = 'q17a_ade2'
YMODS = ['y_ade2', 'y_ade3c']   # 학습지 「부신피질질환」 316–361쪽의 쿠싱 진단 문항(올해 이 수업 p.43–45 범위)
YSEC = {'ant_ade2': 'q17a_ade2', 'ade3_cush': 'q17a_ade2'}   # ade3_cush = y_ade3c(내용은 y_ade3.py) 의 의인성 쿠싱·쿠싱 수술 전후 GC
YSRC = {'ant_ade2': W+'「뇌하수체 전엽질환」 107–139쪽·「부신피질질환」 316–361쪽', 'ade3_cush': W+'「부신피질질환」 316–361쪽'}
PRE = {}
PREFAM = {}
