# 수업 순서와 야마 배치 – 수업(묶음)마다 L_<코드>.py 하나. build_sonju.py 가 읽는다.
# L_<코드>.py 에 정의:
#   ORDER = '1123-5'                       # 수업 순서 정렬 키(날짜-교시)
#   MOD   = 'q01_approach'                 # 티야 모듈(SEC=(섹션명, 교수), Q=[튜플]) 또는 None
#   YMODS = ['y_approach']                 # 야마 모듈(순서 중요)
#   YSEC  = {'approach':'q01_approach'}    # 야마 구역 → 붙일 수업 모듈
#   YSRC  = {'approach':W+'「응급환자의 진료접근」 5–7쪽'}
#   PRE   = {}                             # 수업 전 구역 → (섹션명, 교수, 붙일 수업 모듈 또는 None=맨 뒤)
#   PREFAM= {}
# 환경변수 ONLY=코드1,코드2 이면 그 L_ 파일만 빌드(작업 중 점검용).
import glob,os,importlib
W='학습지 「2026 손상과 주술기의학 학습지」 '
D=os.path.dirname(os.path.abspath(__file__))
MODS=[];YMODS=[];YSEC={};YSRC={};PRE={};PREFAM={}
_only=[x for x in os.environ.get('ONLY','').split(',') if x]
_L=[importlib.import_module(os.path.basename(p)[:-3]) for p in sorted(glob.glob(D+'/L_*.py'))]
_L=[m for m in _L if not _only or m.__name__[2:] in _only]
for m in sorted(_L,key=lambda m:m.ORDER):
  if m.MOD: MODS.append(m.MOD)
  YMODS+=m.YMODS; YSEC.update(m.YSEC); YSRC.update(m.YSRC); PRE.update(getattr(m,'PRE',{})); PREFAM.update(getattr(m,'PREFAM',{}))
