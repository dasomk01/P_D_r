# 야마 선지별 해설 · Asphyxia(y_asph). 태그 c=올해 윤재철 수업(강의록·STT 12/1) / w=학습지에만 / k=수업 외 지식
_L = '강의록(12/1)'
def _a(lst, ans):
  o = list(lst); t, g = o[ans-1]; o[ans-1] = ('정답 – ' + t, g); return o
_PULM1 = _a([('vasodilatation이 아니라 vagally mediated pulmonary vasoconstriction & hypertension(진영호 강의록) – 올해 강의록엔 없음','w'),
  ('chemical pneumonitis – 흡인 폐렴·화학성 폐렴(진영호 강의록)','w'),
  ('pulmonary edema – 후두경련 뒤 폐쇄후 폐부종·저산소 뇌손상에 의한 신경성 폐부종. 올해: 심하면 ARDS(STT 약 38:12), 알고리즘 p.31 rales → 산소·PEEP','c'),
  ('fluid aspiration – 물 흡인(진영호 강의록). 올해: 폐로 들어간 물은 시간이 지나면 흡수(STT 약 38:12)','c'),
  ('bronchospasm – fluid induced bronchospasm(진영호 강의록)','w')],1)
_PULM2 = _a([('Bronchospasm – fluid induced(진영호 강의록)','w'),
  ('Pulmonary vasoconstriction – vagally mediated(진영호 강의록)','w'),
  ('Neurogenic pulmonary edema – hypoxic brain injury(진영호 강의록)','w'),
  ('Thickening of alveolar surfactant – 강의록에 없음(오히려 흡인된 물이 surfactant를 씻어내거나 변성시킴)','k'),
  ('Post-obstructive pulmonary edema – laryngeal spasm 뒤(진영호 강의록)','w')],4)
_HANG = _a([('Venous obstruction – 목 혈관 폐쇄로 뇌에서 피가 못 내려와 뇌부종(STT 약 07:39·18:06, '+_L+' p.16 occlusion of neck vessels)','c'),
  ('Arterial spasm – carotid pressure → 뇌혈류 감소(진영호 강의록). 올해 p.16은 「compression of the carotid sinus」','c'),
  ('Vagal collapse – 경동맥동 압박 → cardioinhibitory reflex → 서맥·무수축('+_L+' p.16)','c'),
  ('Cerebral blood stagnation – venous obstruction의 결과(진영호 강의록), 교수님 「뇌가 붓습니다」','c'),
  ('Mechanical airway compromise alone – 기관은 단단해 안 눌리고 영상에서도 호흡 운동 계속('+_L+' p.16–17, STT 약 07:39·19:40 「숨은 계속 쉬고 있다」)','c')],5)
_HS1 = [('신체 부양(suspending) 유무 – hanging은 몸무게로 조임('+_L+' p.6 「gravitational weight of the body」)','c'),
  ('ligature mark – 둘 다 끈을 쓰면 생김(ligature strangulation도 끈)','c'),
  ('사용된 도구 – 끈은 둘 다 가능, 구분 기준 아님','c'),
  ('Tardieu spots – 점상출혈, 질식 일반 소견으로 구분 기준 아님','k'),
  ('청색증 – 질식 일반 소견','k')]
_HS2 = [_HS1[4], _HS1[3], _HS1[2], _HS1[1], _HS1[0]]
_HS3 = _a([('호흡 유무 – 구분 기준 아님','k'),('맥박 유무 – 구분 기준 아님','k'),('tardieu spots – 질식 일반 소견','k'),('ligature marker – 둘 다 생길 수 있음','c'),
  ('바닥과의 높이 차이 = 몸이 매달렸는지(suspending) – hanging의 정의('+_L+' p.6)','c')],5)
_DRYS = {'dry':('Dry drowning – 진영호 강의록 「best case for resuscitation」(올해 강의록엔 없음, wet/dry 용어는 폐기 권고)','w'),
  'wet':('Wet drowning – 대부분(85%), 흡인된 물로 저산소 악화(진영호 강의록)','w'),
  'fresh':('Fresh water – 올해 '+_L+' p.30: 해수·담수 등 물의 성상은 예후 인자로 쓰지 않음, STT 약 29:56 「그런 건 중요하지 않고」','c'),
  'salt':('Salt water – 물의 성상은 예후와 무관(p.30, STT 약 29:56)','c'),
  'imm':('Immersion syndrome – 찬물에 잠길 때의 반사성 심정지 개념. 올해 수업: immersion은 얼굴이 물 위(STT 약 09:27)','k')}
_DRY1 = _a([_DRYS['dry'],_DRYS['wet'],_DRYS['fresh'],_DRYS['salt'],_DRYS['imm']],1)
_DRY2 = _a([_DRYS['fresh'],_DRYS['salt'],_DRYS['imm'],_DRYS['dry'],_DRYS['wet']],4)
_PATH = [('초기 치료는 물 type과 무관 – 진영호 강의록, 올해도 물의 성상은 예후 인자 아님(p.30, STT 약 29:56)','c'),
  ('CNS 일차 손상은 sustained hypoxemia, reperfusion은 이차 손상(진영호 강의록). 올해: 저산소증 기간이 예후를 결정(p.29)','c'),
  ('liquid-air interface → involuntary laryngospasm이 일차 기여 인자(진영호 강의록) – 올해 강의록엔 없음','w'),
  ('익수 심정지의 흔한 원인은 저산소증, 일부는 부정맥('+_L+' p.30) – QT prolongation 아님','c'),
  ('구조 즉시 CPR – 올해 p.29 「안전에 문제가 없다면 물에서 구조하는 즉시 목격자 심폐소생술」이지만 「물속에서」·호흡/맥박 조건 없는 일반화라 애매','c')]
_JUD = _a([('distraction of the head는 교수형(judicial)의 기전 – 경추 골절-탈구·척수 절단('+_L+' p.16, STT 약 18:47)','c'),
  ('distraction은 교수형 기전, airway obstruction은 주 기전 아님','c'),
  ('distraction은 교수형 기전','c'),
  ('Venous obstruction – Arterial spasm – Vagal collapse(진영호 강의록) / 올해 p.16 neck vessel occlusion + carotid sinus 압박','c'),
  ('airway compromise는 minimal role – 기도는 안 막힘(STT 약 19:40)','c')],4)
X = {
 ('asph-pulm',2025,'객86'): _PULM1,
 ('asph-pulm',2021,'객26'): _PULM2,
 ('asph-hang',2025,'객87'): _HANG,
 ('asph-hs',2022,'객29'): _a(_HS1,1),
 ('asph-hs',2019,'객5'): _a(_HS2,5),
 ('asph-hs',2017,'객13'): _HS3,
 ('asph-dry',2021,'객25'): _DRY1,
 ('asph-dry',2020,'객23'): _DRY2,
 ('asph-patho',2016,'객21'): _a(_PATH,3),
 ('asph-patho',2016,'객22'): [('학습지 해설도 ①은 틀림 – '+_PATH[0][0],'c'),('학습지 해설도 ②는 틀림 – '+_PATH[1][0],'c'),('⚖️ 해석 1(같은 문제 2016 객21·2015 객33 정답) – '+_PATH[2][0],'w'),('학습지 해설도 ④는 틀림 – '+_PATH[3][0],'c'),('⚖️ 해석 2(이 카드 학습지 정답) – '+_PATH[4][0],'c')],
 ('asph-judicial',2015,'객32'): _JUD,
}
