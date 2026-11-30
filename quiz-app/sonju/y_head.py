# 야마(기출) · 「두경부 손상」(신경외과) 학습지 510–522쪽 전부 (원문·정답 그대로)
# p.510 표지(2016–2018·2022 고은정, 2019–2021 최하영, 2023 고은정·오영민, 2025 박정수·오영민 「두부 손상은 출제 X」)
# → p.511–520 문제(2025→2016), p.521 빈 쪽, p.522 「김태윤 교수님」 간지(문제 없음).
# 구역: 'head'  = 두부 손상 문항(고은정·최하영·이종명 출제, 올해 박정수 교수님 담당) → q12_head 뒤
#       'spine' = 경추(척추·척수) 손상 문항(오영민 출제) → L_spine.py 에서 q14_spine(11/30 1교시) 뒤
# 같은 주제가 여러 해 나오면 같은 묶음에 연이어 둔다.
H='head'; SP='spine'
KE='고은정'; CH='최하영'; LJ='이종명'; OY='오영민'; EJ='은종필'
_GCS=('GCS – Eye: 자발 4 / 부르면 3 / 통증에 2 / 없음 1. Verbal: 지남력 정상 5 / 혼돈된 대화(disoriented, confused) 4 / 부적절한 단어·소리지르기 3 / '
      '알아들을 수 없는 신음 2 / 없음 1. Motor: 명령 따름 6 / 국소화(localize) 5 / 회피(withdrawal) 4 / 비정상 굴곡 3 / 신전 2 / 없음 1. '
      '「GCS score를 물어보는 문제는 고은정 교수님의 킹야」.')
_LIG=('후두–경추 연결부 인대: ① apical ligament of dens ② alar ligament ③ cruciate ligament의 superior longitudinal fibers '
      '④ cruciate ligament의 transverse ligament of atlas ⑤ cruciate ligament의 inferior longitudinal fibers.')
_ODO=('Odontoid process fx: Type 1 = apex 골절, Type 2 = base 골절, Type 3 = C2 body 골절. 치료 – anterior odontoid screw(transverse ligament가 intact해야 가능), '
      'posterior C1–C2 screw fixation. 수술 후 사진(전방 나사못 1개)으로 판단. 강의록엔 type 3 사진이 있었는데 시험엔 type 2.')
Y=[
# ── p.511 (2025, 오영민 – 「두부 손상은 출제 X」)
(SP,'head-sp-tl',2025,'객95','다음은 후두부와 경추부 연결 부위의 해부학적 구조물을 나타낸 그림이다. 이 곳은 여러 가지 인대 구조물들이 척추의 안정성에 중요한 역할을 한다. 다음 중 Transverse ligament는 무엇인지 고르시오.',
 ['그림의 ①','그림의 ②','그림의 ③','그림의 ④','그림의 ⑤'],[4],_LIG+' → transverse ligament of atlas = ④.',['그림 문항','2023 객33(같은 그림, alar ligament)과 같은 그림'],OY),
(SP,'head-sp-atlas',2025,'객96','다음은 64세 남자환자로 낙상 후 경부통증을 주소로 내원한 환자의 CT사진이다. 경추 1번의 anterior arch와 posterior arch의 골절이 관찰되는데 이를 Jefferson type와 Gehweiler type에 따라 분류하면 어떤 type에 해당하는 지를 고르시오.',
 ['Jefferson I, Gehweiler I','Jefferson II, Gehweiler II','Jefferson II, Gehweiler III','Jefferson II, Gehweiler IV','Jefferson III, Gehweiler III'],[3],
 'Jefferson: I isolated arch / II both arches / III lateral mass 위주. Gehweiler: anterior·posterior arch 동시 골절 = type 3(유합술 = 횡인대 파열 → IIIb). 강의록 표(Jefferson 2·Gehweiler 3)와 그림(Jefferson III·Gehweiler III)이 달라 이의제기 → 교수님이 「그림이 잘못되었음을 인정, 정답은 달라지지 않음」.',
 ['그림 문항','학습지 정답 표기 「③?」 – 이의제기에 교수님이 표가 맞고 그림이 틀렸다고 답해 ③ 유지','선지는 학습지 표(Jefferson type / Gehweiler type)를 글로 옮김'],OY),
# ── p.512 (2023)
(H,'head-gcs',2023,'객29','환자를 불렀을 때 눈을 뜨고, 상황에 맞지 않는 대답을 하며 지남력이 떨어진 모습을 보이고, 통증 자극을 withdrawal 하는 반응을 보이는 환자의 GCS 점수는 몇 점인지 고르시오.',
 ['E2 V3 M4','E2 V3 M5','E3 V3 M3','E3 V4 M4','E4 V3 M5'],[4],_GCS+' 문제의 환자 = E3 V4 M4.',[],KE),
(H,'head-gcs',2022,'객20','부르는 소리에 눈을 뜨지 못하고 통증을 가해야 눈을 뜨며, 알아들을 수 없는 소리를 내고, 통증자극에 회피하는 형태의 운동반응을 보이는 경우 GCS는 몇점인가?',
 ['E 2 V 2 M 4','E 2 V 3 M 3','E 3 V 2 M 4','E 3 V 3 M 3','E 4 V 2 M 5'],[1],'성인의 GCS score 산출 – 통증에 개안 2, 알아들을 수 없는 소리 2, 회피 4 → E2 V2 M4.',[],KE),
(H,'head-gcs',2019,'주1','부르는 소리에 눈을 뜨지 못하고 통증을 가해야 눈을 뜨며, 알아들을 수 없는 소리를 내고, 통증 자극에 withdrawal하는 형태의 운동반응을 보이는 경우 glasgow coma scale 몇 점으로 확인되는지 쓰시오.',
 [],[],'정답 8점 – 통증을 가해야 눈을 뜸 2점 + 알아들을 수 없는 소리 2점 + 통증자극에 도피성 반응 4점 = 8점.',['주관식 – 학습지 답: 8점','2022 객20과 같은 상황(답 E2V2M4)'],CH),
(H,'head-gcs',2018,'객18','통증 자극에 눈을 뜨고 음성언어적인 명령에는 끙끙거리는 소리만 내며, 통증자극을 주었을 때 자극으로부터 피하려는 동작이 보이면 GCS 몇 점인지 고르세요.',
 ['3','8','10','13','15'],[2],'개안: 통증 자극에 개안 2 / 언어: 신음이나 이해할 수 없는 말 2 / 운동: 통증자극을 피하려는 정상 굴곡 4 → 2+2+4 = 8점(stupor).',[],KE),
(H,'head-gcs',2017,'객19','눈은 자발적으로 뜨고 묻는 질문에 엉뚱한 대답을 하고 통증자극을 주었더니 손으로 만지는 반응을 보였다면 GCS점수는?',
 ['3점','5점','10점','13점','15점'],[4],'눈은 자발적으로 뜸 4 + 질문에 엉뚱한 대답 4 + 통증 부위를 손으로 만지는 반응 5 → GCS 13점.',[],KE),
# ── p.513–514 (2023, 오영민)
(SP,'head-sp-odont',2023,'객32','다음 사진은 전동 킥보드를 타다가 넘어진 후 발생한 경부 통증을 주소로 내원한 26세 남자 환자의 C-spine CT, X-ray, MRI 사진이다. Axis (C2) fracture가 관찰되어 수술적 치료를 시행하였다. C2 fracture (odontoid Fx.)의 type과 수술명을 고르시오.',
 ['Odontoid Fx. Type I – 환추+축추 유합술(C1-C2 screw fixation)','Odontoid Fx Type II – 전방 치상돌기 나사못 고정(anterior odontoid screw fixation)','Odontoid Fx Type II – 환추+축추 유합술(C1-C2 screw fixation)','Odontoid Fx Type III – 전방 치상돌기 나사못 고정(anterior odontoid screw fixation)','Odontoid Fx Type III – 환추+축추 유합술(C1-C2 screw fixation)'],[2],
 _ODO,['그림 문항','선지는 학습지 표(진단명 / 수술명)를 한 줄로 옮김','올해 처음 생긴 파트 – 수업 끝 무렵 atlas fracture·SLICS score·odontoid process fracture 티야 3개 중 출제'],OY),
(SP,'head-sp-alar',2023,'객33','다음은 후두부와 경추부 연결 부위의 해부학적 구조물을 나타낸 그림이다. 이 곳은 여러가지 인대 구조물들이 척추의 안정성에 중요한 역할을 한다. 다음 중 Alar ligament는 무엇인지 고르시오.',
 ['그림의 ①','그림의 ②','그림의 ③','그림의 ④','그림의 ⑤'],[2],_LIG+' → alar ligament = ②. 야마는 근골격계 2022 은종필 교수님 야마를 그대로 가져옴.',['그림 문항','2025 객95와 같은 그림(그때는 transverse ligament)'],OY),
(SP,'head-sp-alarmsk',2022,'객55','다음은 후두부와 경추부를 연결하는 해부학적 구조물을 나타낸 것이다. Alar ligament는 무엇인가?',
 ['그림의 ①','그림의 ②','그림의 ③','그림의 ④','그림의 ⑤'],[2],
 '1번 Apical ligament of dens(치아끝인대), 2번 Alar ligament(날개인대), 3번 Superior longitudinal fiber, 4번 Transverse ligament of atlas(환추가로인대), 5번 Inferior longitudinal fiber → 답 ②.',
 ['그림 문항','손주술 기출이 아님 – 학습지 2023 객33 해설 상자에 참고로 실린 근골격계 2022 은종필 교수님 「cervical spine trauma」 야마(복원자 유다원)','그림에 복원자가 이름표(Alar ligament 등)를 표시해 둔 상태 그대로'],EJ),
# ── p.515–516 (2021–2020, 최하영)
(H,'head-edh',2021,'객35','70세 남자가 교통사고 후 의식 불명 상태로 응급실에 내원하였다. GCS score는 E2V2M5였으며 좌측 편마비 소견 관찰되었다. 시행한 CT소견은 다음과 같다. 다음 중 의심되는 진단은?',
 ['외상 뇌내출혈 (traumatic intracerebral hemorrhage)','급성 경막하 출혈 (acute subdural hemorrhage)','급성 경막외출혈 (acute epidural hemorrhage)','급성 지주막하 출혈 (acute subarachnoid hemorrhage)','목동맥 해면정맥동루 (carotid-cavernous fistula)'],[3],
 '각각 출혈의 모양을 외워두기 – 경막외출혈: lens form / 경막하 출혈: crescent form / 뇌내출혈: 예후가 안좋음.',['그림 문항'],CH),
(H,'head-sdh',2021,'객36','23세 남자 환자 보행자 교통사고 후 반혼수의 의식 상태로 응급실에 내원하였다. 내원 당시 신경학적 검사상 자극을 주었을 때 눈을 뜨지 않았으며, 얕은 신음 소리를 내고 통증에 비정상적으로 굴곡하는 양상이 관찰되었다. 동공의 크기는 7mm/3mm 였다. 응급실 내원하여 시행한 brain CT는 다음과 같다. 다음 처치는?',
 ['경과관찰','코일 색전술','두개골 성형술','개두술 및 혈종제거술','뇌실 복강 단락술'],[4],
 '출혈 모양이 crescent form → 경막하 출혈(작년 문제는 병명을 물어봄). 올해는 더 광범위한 경막하출혈 사진을 주고 치료법 – 광범위한 hemorrhage는 ICP가 상승해 사망하기 전에 빨리 응급수술로 혈액을 제거해야 한다고 수업 시간에 말씀하심.',['그림 문항'],CH),
(H,'head-sdh',2020,'객10','다음 사진의 진단은?',
 ['뇌 내 출혈','경막외 출혈','경막하 출혈','(선지복원실패)','(선지복원실패)'],[3],
 '탈야 문제 – crescent form 하나 믿고 ③. ① 뇌내출혈은 ②·③과 달리 skull에 인접해서 출혈이 나타나지 않음. ② epidural hemorrhage는 lens form.',
 ['그림 문항','학습지 사진은 복원자가 구글에서 받아온 비슷한 사진(실제 시험 사진 아님)','④⑤ 선지 복원 실패'],CH),
# ── p.517 (2019)
(H,'head-hern',2019,'주2','뇌압상승으로 인하여 발생한 brain herniation 중 falx 아래로 cingulate gyrus와 ACA가 herniation되어 하지의 근력저하가 주증상으로 관찰되는 herniation을 쓰시오.',
 [],[],'정답 subfalcine herniation(정중탈출, midline herniation). 이종명 교수님 강의록 9슬라이드엔 herniation 종류 세 가지와 모식도만. 윤재철 교수님이 공개한 모범 답안(교수님도 「처음 듣는 용어」라고).',
 ['주관식 – 학습지 답: subfalcine herniation','19년엔 이종명 교수님 강의를 최하영 교수님이 대신함'],LJ),
# ── p.519–520 (2018–2016, 고은정)
(H,'head-ivh',2018,'객19','다음 중 가장 예후가 좋지 않을 것을 예상할 수 있는 외상성 뇌출혈을 고르시오.',
 ['뇌경막외 출혈','외상성 뇌지주막하출혈','외상성 뇌실내 출혈','뇌좌상','뇌진탕'],[3],
 '외상성 뇌실내 출혈 – 충격 시 뇌실벽이 늘어나며 상의하부 정맥 파열 또는 자르기 손상으로 뇌실 벽 혈관 손상. 빈도는 드물지만 외상 정도가 심하고 동반 뇌손상이 많아 예후 불량(수업 때 「가장 예후가 불량」 – 티야). 기전은 간충좌상(intermediate coup injury).',[],KE),
(H,'head-mech',2017,'객20','소아학대 환자에게 생기는 손상의 주요 기전은?',
 ['전위','회전','각가속도','충돌','충동'],[3],
 '관성: 전위(translation)·회전(rotation)·각(angular) 가속(전위와 회전이 동시 – 대부분 두부손상의 기전). 충돌 = 접촉현상 + 관성효과, 충동 = 관성효과만. 강의록엔 없지만 수업에서 소아학대는 주로 shaken baby syndrome → 각가속도.',
 ['학습지 정답 상자 번호가 「객18」로 적혀 있으나 이 문제(객20)의 해설·정답(③)'],KE),
(H,'head-diffuse',2017,'객21','미만성 뇌손상의 기전으로 발생한 병변은?',
 ['선상두개골 골절','분쇄골절','뇌경막하 출혈','뇌좌상','뇌진탕'],[5],
 '국소 뇌손상: 두개강내 혈종(경막외·경막하 혈종, 경막하 수종, 뇌내혈종, 뇌좌상·열상, 외상성 SAH, 외상성 IVH). 미만성 뇌손상: 뇌진탕(관성력, 구조적 변화 없는 일과성 기능 부전), 미만성 축삭손상(자르기가 주된 기전, CT상 병소 없이 혼수 6시간 이상, 뇌량·기저핵·뇌실주위·상소뇌각 작은 출혈).',[],KE),
(H,'head-alert',2016,'주23','의식이 청명하다는 의미는? Glasgow Coma Scale은?',
 [],[],'① 의식이 청명하다: 적절한 반응을 보인다, 의식이 명료하다, alert 하다, GCS가 15점이다. ② Glasgow Coma Scale(GCS) – 개안 4·언어 5·운동 6.',['주관식 – 학습지 답: alert(의식 명료, 지남력 정상) = GCS 15점'],KE),
]
