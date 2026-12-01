# 야마(기출) · 「Asphyxia」(응급의학과) 학습지 64–73쪽 전부 (원문·정답 그대로).
# 64쪽 = 단원 표지(2015–2025 진영호 교수님 「Asphyxia」), 73쪽 = 2015 객33 해설 이어짐 – 문제 없음. 그림 문항 없음.
# 쪽별 문제: 65쪽 4(2025 객86·87, 2023 객61·62) / 66쪽 4(2022 객29, 2021 객23·24·25) / 67쪽 3(2021 객26, 2020 객22·23)
#           68쪽 3(2019 객5·6, 2018 객16) / 69쪽 2(2018 객17, 2017 객13) / 70쪽 2(2017 객14, 2016 객21) / 71쪽 1(2016 객22) / 72쪽 2(2015 객32·33) = 21문항.
# 올해 이 주제는 윤재철 교수님 12/1 3교시 「익수 및 질식」 – 점검은 yexp_asph.py.
# (같은 단원 익수 문항 일부는 김소은 「물리적 손상」 학습지(y_phys.py 구역 phys)에 따로 있음 – 여기로 옮기지 않음.)
S='asph'
JY='진영호'
_PULM='익수의 호흡기 효과(진영호 강의록): fluid aspiration – vagally mediated pulmonary vasoconstriction & hypertension / fluid induced bronchospasm / post-obstructive pulmonary edema following laryngeal spasm / neurogenic pulmonary edema due to hypoxic brain injury / pneumonia or chemical pneumonitis.'
_HANG='목맴(교수형 아닌) 병태생리: venous obstruction → cerebral stagnation·hypoxia·unconsciousness → muscle tone relaxation, final arterial and airway obstruction / arterial spasm(carotid pressure) → low cerebral blood flow·collapse / vagal collapse(carotid sinus pressure, parasympathetic tone↑). 「none of the proposed mechanisms emphasize airway compromise alone」 – mechanical airway compromise는 minimal role, 결국 cerebral hypoxia·ischemic neuronal death.'
_HS='Hanging: suspension of the body by ligature which encircles the neck, the constricting force being the weight of the body. Strangulation: constriction of neck by ligature or by any means without suspending the body → 구분은 신체 부양(suspending) 유무. strangulation 안에 hanging이 속함.'
_DRY='dry drowning(atypical): 물이 nasopharynx·larynx에 들어가 심한 laryngeal spasm, 폐로 들어가는 물은 아주 적음(10–15%) → 「best case for resuscitation」(진영호 강의록). 다만 wet·dry·near·secondary drowning 용어는 폐기 권고(같은 강의록).'
_PATH='진영호 강의록: 초기 치료는 물 type과 무관(전해질 이상만 염도 관련) / CNS 일차 손상 = sustained hypoxemia, reperfusion은 이차 손상 / initial breath hold → liquid in oropharynx·larynx → involuntary laryngospasm(일차 기여 인자) → O2 고갈·CO2 저류 → laryngospasm 풀림 → gasping·흡인 → hypoxemia·acidosis 악화.'
Y=[
# ───── 65쪽 ─────
(S,'asph-pulm',2025,'객86','익수에 따른 호흡기에 미치는 효과들이다. 옳지 않은 것은?',
 ['pulmonary vasodilatation','chemical pneumonitis','pulmonary edema','fluid aspiration','bronchospasm'],[1],
 '항상 나오던 문제. vasodilatation이 아니라 vasoconstriction. '+_PULM,[],JY),
(S,'asph-pulm',2023,'객61','익수에 다른 호흡기에 미치는 효과들이다. 옳지 않은 것은?',
 ['pulmonary vasodilation','chemical pneumonitis','pulmonary edema','fluid aspiration','bronchospasm'],[1],
 '선지의 pulmonary vasodilation이 아닌 vasoconstriction이 맞음. 비슷한 주제에 새 선지가 나온 문제 – 시험 전 강의록을 한 번 읽어 보길 추천. '+_PULM,[],JY),
(S,'asph-hang',2025,'객87','35세 여자가 목맴후 사망상태로 119에 의해 실려왔다. 이 환자를 사망에 이르게 한 뇌 저산소증과 허혈성 신경계 손상의 유발병태생리 기전으로 가능성이 낮은 것은?',
 ['Venous obstruction','Arterial spasn','Vagal col lapse','Cerebral blood stagnation','Mechanical airway compromise alone'],[5],
 '작년 야마와 같은 문제이자 거의 매년 나오는 문제. 수업에서 airway 자체가 닫혀서 죽는 것이 아니라고 함. '+_HANG,['선지 ② 「spasn」·③ 「col lapse」는 학습지 원문 표기 그대로(spasm·collapse)'],JY),
(S,'asph-hang',2023,'객62',None,None,None,
 '①④ vein이 눌려 venous return이 안 되고 cerebral stagnation, ② carotid sinus pressure → arterial spasm, ③ reflex로 부교감 항진 → bradycardia·collapse, ⑤ minimal role.',[],JY),
# ───── 66쪽 ─────
(S,'asph-hang',2021,'객24',None,None,None,
 '이런 모든 과정들이 같이 작용해야 죽을 수 있고, airway compromise는 작은 역할 – 그것만으로는 죽을 수 없음.',[],JY),
(S,'asph-hang',2020,'객22',None,None,None,
 '정리: venous obstruction(cerebral stagnation) → arterial spasm → vagal collapse. 18야마 해설에 윤재철 교수님 「목매서 응급실에 실려오는 환자들을 보면 기도는 잘 안 막혀 있다」.',[],JY),
(S,'asph-hang',2018,'객16',None,None,None,
 '진영호 강의록 <Pathophysiology> slide 12, 13. (윤재철 교수님 해설 강의 comment) 「목매서 응급실에 실려오는 환자들을 보면 기도는 잘 안 막혀 있다」 – 이 한 마디만 하고 넘어감.',[],JY),
(S,'asph-hs',2022,'객29','35세 자가 목맴 후 사망상태로 119에 의해 실려왔다. 병력 청취에 있어 hanging과 strangulation을 구분하기 위해 구조대원에게 질문해야 할 구조당시의 상황이나 특징으로 옳은 것은?',
 ['신체 부양 (suspending) 유무','ligature mark의 유무','사용된 도구의 종류','Tardieu spots의 유무','청색증의 유무'],[1],
 '킹야. hanging과 strangulation을 구분하려면 신체부양(suspending) 유무 확인. '+_HS,['문제의 「35세 자가」는 학습지 원문 그대로(「35세 여자가」로 보임)'],JY),
(S,'asph-hs',2021,'객23',None,None,None,
 '빈출 문제. '+_HS,[],JY),
(S,'asph-hs',2019,'객5','50세 남자가 폭염후 사망상태로 119에 의해 실려왔다. 병력 청취에 있어 hanging 과 strangulation 을 구분하기 위해 구조대원에게 질문해야 할 상황이나 특징으로 옳은 것은?',
 ['청색증의 유무','Tardieu spots 유무','사용된 도구의 종류','ligature mark의 유무','신체의 부양(suspending) 유무'],[5],
 'Hanging과 Strangulation의 정의상 차이는 신체의 부양 유무 – 교수님이 수업 시간에 둘의 차이를 아는 것이 중요하다고 함(진영호 PPT slide 9). '+_HS,['「폭염후」는 학습지 원문 그대로 – 「목맴후」의 오기로 보임'],JY),
(S,'asph-hs',2017,'객13','35세 여성이 목맴을 주소로 119 구조대원에게 실려왔다. 병력청취에 있어 hanging 과 strangulation 을 구분하기위해 구급대원에게 질문해야할 상황이나 특징으로 옳은 것은?',
 ['호흡의 유무','맥박의 유무','tardieu spots','ligature marker','구조당시 환자와 바닥사이의 높이 차이'],[5],
 'body의 suspending 여부가 둘을 구분하는 가장 큰 차이 → 구조 당시 환자와 바닥 사이 높이 차이(진영호 PPT slide 9). '+_HS,['선지 ⑤ 끝의 「객2.」는 학습지 편집 잔여물이라 뺌'],JY),
(S,'asph-dry',2021,'객25','submersion injury 환자들 중 심폐소생술에 가장 잘 반응할 환자는?',
 ['Dry drowning','Wet drowning','Fresh water drowning','Salt water drowning','Immersion syndrome'],[1],
 '야마에서 자주 출제. 강의록 문구(best case for resuscitation)에 따라 dry drowning. '+_DRY,[],JY),
# ───── 67쪽 ─────
(S,'asph-pulm',2021,'객26','Drowning에 환자들에게서 나타날 수 있는 pulmonary effects이다. 가능성이 낮은 것은?',
 ['Bronchospasm','Pulmonary vasoconstriction','Neurogenic pulmonary edema','Thickening of alveolar surfactant','Post-obstructive pulmonary edema'],[4],
 '이 중 강의록에 없는 것은 ④. '+_PULM,[],JY),
(S,'asph-dry',2020,'객23','submersion인 환자에서 심폐소생술을 시행했을 때 가장 반응이 좋은 경우는?',
 ['fresh water drowning','salt water drowning','immersion syndrome','dry drowning','wet drowning'],[4],
 'drowning 환자 중 심폐소생술을 했을 때 가장 예후가 좋은 경우는 dry. '+_DRY,[],JY),
# ───── 68쪽 ─────
(S,'asph-pulm',2019,'객6','Drowning 환자들에게서 나타날수 있는 pulmonary effects로 가능성이 낮은 것은?',
 ['Bronchospasm','Pulmonary vasoconstriction','Neurogenic pulmonary edema','Thickening of alveolar surfactant','Postobstructive pulmonary edema'],[4],
 '1·2·3·5번은 강의록 Drowning part의 Pulmonary effects 슬라이드에 있음, ④ Thickening of alveolar surfactant는 없음. '+_PULM,[],JY),
# ───── 69쪽 ─────
(S,'asph-dry',2018,'객17',None,None,None,
 'p.31 the most important contributory factors to morbidity and mortality – hypoxemia and acidosis, multiorgan effects / p.33 표 dry drowning 10–15% / p.38 best case for resuscitation, 교수님도 CPR 시 가장 예후가 좋다고 함(야마에 자주 나옴).',[],JY),
# ───── 70쪽 ─────
(S,'asph-dry',2017,'객14',None,None,None,
 '진영호 강의록 p.31·33·38 – dry drowning은 best case for resuscitation, 수업 시간에도 CPR 시 가장 예후가 좋은 경우는 dry라고 함.',[],JY),
(S,'asph-patho',2016,'객21','익수 환자의 사망과 이환에 대한 병태생리학적 설명으로 옳은 것은?',
 ['초기 치료는 담수나 해수 등의 물 type에 따라 다르다.','중추신경계 손상은 일차적으로 reperfusion injury에 의한다.','Liquid air interface의 존재로 인한 involuntary laryngospasm이 일차적 기여 인자이다.','대부분 심정지의 발생 원인은 QT prolongation에 의한 polymorphic VT이다.','물속에서 구조된 환자는 바로 심폐소생술을 시행한다.'],[3],
 '2015년도 기출과 완벽하게 같은 문제. ① 초기 치료는 물 type과 무관 ② CNS 일차 손상은 sustained hypoxemia, reperfusion은 secondary ③ 정답 ④⑤ 강의록에 없음. '+_PATH,[],JY),
# ───── 71쪽 ─────
(S,'asph-patho',2016,'객22','익수환자의 사망과 이환에 대한 병태생리학적 설명으로 옳은 것은?',
 ['초기치료는 담수나 해수 등의 물 type에 따라 다르다.','중추신경계 손상은 일차적으로 reperfusion injury에 의한다.','liquid air interface의 존재로 인한 involuntary laryngospasm이 일차적 기여 인자이다.','대부분 심정지의 발생 원인은 QT prolongation 에 의한 polymorphic VT이다.','물속에서 구조된 환자는 바로 심폐소생술을 시행한다.'],[],
 '학습지 정답 칸 ⑤(복원자 김에스더). 해설: ① 물 type과 무관 ② 일차 손상은 sustained hypoxemia ③ liquid-air interface → involuntary laryngospasm ④ QT prolongation이 아니라 long QT syndrome 환자가 물속 arrhythmia로 익사할 위험이 큼 ⑤ 「강의시간에 교수님께서 물 밖으로 구조해서 바로 CPR한다고 하셨습니다」 → 정답 ⑤. '+_PATH,
 ['같은 해(2016) 객21·2015 객33의 같은 문제는 정답 ③ – 이 카드만 학습지 정답이 ⑤로 갈림',
  '⚖️ 두 해석: ③ 진영호 강의록 병태생리(laryngospasm이 일차 기여 인자) / ⑤ 강의 중 「구조하면 바로 CPR」 발언·올해 윤재철 강의록 p.29 「안전에 문제가 없다면 물에서 구조하는 즉시 목격자 심폐소생술 시행」(단, 「물속에서」·호흡·맥박 조건 없음이 걸림) → 채점 제외'],JY),
# ───── 72쪽 ─────
(S,'asph-judicial',2015,'객32','교수형이 아닌 목맴에 의한 사망률 이환률의 병태생리적 기전은 무엇인가?',
 ['distraction of the head - Venous obstruction - airway obstruction','distraction of the head - Vagal collapse - airway obstruction','distraction of the head - Arterial spasm - Vagal collapse','Venous obstruction - Arterial spasm - Vagal collapse','Venous obstruction – Arterial spasm - airway compromise'],[4],
 '교수형(judicial hanging): distraction of the head from the neck and torso, upper cervical spine fracture(hangman fracture, C2), spinal cord transection. 그 밖(manual choking, ligature, postural asphyxiation): '+_HANG,[],JY),
(S,'asph-patho',2015,'객33','익수환자의 사망과 이환에 대한 병태생리학적 설명으로 옳은 것은?',
 ['초기치료는 담수나 해수 등의 물 type에 따라 다르다.','중추신경계 손상은 일차적으로 reperfusion injury에 의한다.','liquid air interface의 존재로 인한 involuntary laryngospasm이 일차적 기여 인자이다.','대부분 심정지의 발생 원인은 QT prolongation 에 의한 polymorphic VT이다.','물속에서 구조된 환자는 바로 심폐소생술을 시행한다.'],[3],
 '물이 들어와 liquid-air interface가 생기면 숨을 못 쉬게 되어 일차 기여 인자 involuntary laryngospasm. ④⑤ 보기는 강의록에 없음. '+_PATH,[],JY),
]
