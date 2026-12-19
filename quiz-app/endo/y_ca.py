# 야마(기출) – 학습지 「2026 내분비대사학 학습지_최종」 단원 「칼슘과 무기인 대사」 180–197쪽(박지현; 2011–2013 김지혜) + 「칼슘 결핍 및 기타」 215쪽 2011 객25.
# 원문·정답 그대로(180–197쪽 본문 전부 읽음, 쪽 이미지 182–189 확인). 180쪽 = 단원 표지. 문제 34개(2014 객44 「Vitamin D 결핍 원인」은 저칼슘혈증 수업 범위 → 제외, audit/ca_map.md).
# 올해 12/16 4교시(18번 강의록 p.1–8) + 5교시 앞부분(p.9–20, STT 00:48–28:03) 내용 → 구역 ca(q17_ca). 묶음은 주제 단위 – 같은 문제끼리는 yrep_ca.py RG.
S='ca'
PJ='박지현'; KJ='김지혜'
_LAB50='Na ⁺ 149 mEq/dL (참고치, 135-150),\nK ⁺ 3.8 mEq/dL (참고치, 3.5-5.5),\nAlbumin 4.0 g/dL (참고치, 3.5-5.3),\nCalcium 16 mg/dL (참고치, 8.7-10.2),\nPhosphorus 3.0 mg/dL (참고치, 2.5-4.3),\nCreatinine 2.0 mg/dL,\nPTH 1 pg/mL (참고치, 8-51)'
_LAB17='Na+ 149 meq/dL (참고치, 135-150)\nK+ 4.5 meq/dL (참고치, 3.5-5.5)\nAlbumin 4.0 g/dL (참고치, 3.5-5.3)\nCalcium 13.8 mg/dL (참고치, 8.7-10.2)\nPhosphorus 3.0 mg/dL (참고치, 2.5-4.3)\nCreatinine 2.0mg/dL'
_HYD='강의록 p.17: 경한(≤12) 수분 공급 / 12–15 적극적 수분 공급 후 약 선택 / ≥15 빠른 교정(IV 비스포스포네이트·SC denosumab), 첫 24–48시간 생리식염수 → 심장·신장 기능이 괜찮으면 loop diuretic. p.20 Table 422-4: hydration·forced diuresis onset hours.'
_PTHN='강의록 p.12 진단적 접근: ① total Ca·albumin(진짜 고칼슘혈증) ② 병력청취 ③ PTH(two-site intact assay) – 증가 → 일차성 HPT, 억제 → 악성종양(PTHrP 측정).'
Y=[
# ── 칼슘·인 생리 ──
(S,'ca-physio',2025,'객49','다음은 인체의 칼슘 및 인 대사에 대한 내용이다. 옳지 않은 것은?',
 ['Total calcium의 약 50%는 단백질 등과 결합하여 순환한다.','칼슘은 신장에서 약 85% 이상이 재흡수된다.','Calcitonin은 혈중 칼슘의 주된 조절자이다.','혈중 인 수치는 오전 7-10시에 가장 낮다.','정상적인 TRP(Tubular Reabsorption of filtered Phosphate)는 약 90%이다.'],
 [3],'정답 ③ – 혈중 칼슘의 주된 조절자는 PTH와 1,25(OH)₂D, 칼시토닌은 역할이 적다(학습지, 강의록 p.2–6).',[],PJ),  # 학습지 181쪽
(S,'ca-physio',2017,'객30','칼슘대사 조절과 관련된 설명으로 옳지 않은 것은?',
 ['혈중 칼슘농도는 위장관, 뼈 및 신장의 작용에 의해 조절된다.','장관에서 칼슘의 흡수는 주로 비타민D에 의존하여 조절된다.','뼈는 순간적 칼슘조절에 가장 중요한 기관이다.','혈중 이온형 칼슘은 전체 칼슘의 50%이다.','알부민 감소시 전체 칼슘치는 감소된다.'],
 [3],'정답 ③ – kidney is the most important moment-to-moment regulator of serum calcium(학습지, 강의록 p.3).',[],PJ),  # 학습지 187쪽
(S,'ca-physio',2011,'객38','칼슘 대사에 관여하는 호르몬 작용에 관한 다음 설명 중 맞는 것은?',
 ['부갑상선 호르몬은 뼈에서 칼슘이 빠져나가는 것을 억제한다.','부갑상선 호르몬은 신장에서 칼슘 흡수를 증가시킨다.','비타민 D는 장에서 칼슘 흡수를 억제한다.','칼시토닌은 뼈에서 인(phosphate)이 빠져나가는 것을 증가시킨다.','칼시토닌은 신장에서 칼슘 흡수에 관여하는 비타민 D를 활성화시킨다.'],
 [2],'정답 ② – PTH는 신장 칼슘 재흡수 증가. 칼시토닌은 C-cell, 일부 동물에서 PTH 길항, 수질암 종양표지자(학습지).',[],KJ),  # 학습지 197쪽
(S,'ca-physio',2016,'객36','생리학적으로 active vitamin D(1,25(OH)vit.D)의 생성과 관련된 효소의 주요 활성촉진 인자는?',
 ['Hypophosphatemia','Hypomagnessemia','Hypercalcemia','FGF21','FGF23'],
 [1],'정답 ① – 비타민 D는 혈중 칼슘·인을 올리므로 둘이 낮을 때 생성 효소가 활성화된다. FGF23은 1α-hydroxylase 억제(학습지).',[],PJ),  # 학습지 189–190쪽
# ── 진짜 고칼슘(저칼슘)인지 – 알부민 ──
(S,'ca-alb',2011,'객25','50세 남자 환자가 검진에서 칼슘 7.2mg/dl로 측정되었다. 특별한 증상이 없는 이 환자에서 다음 단계로 확인해야 하는 검사는?',
 ['25(OH)D','1,25(OH) 2 D','부갑상샘호르몬','마그네슘','혈청 알부민'],
 [5],'정답 ⑤ – 총칼슘의 50%는 결합형이라 결합단백질(알부민)이 줄면 총칼슘이 낮아 보임 → (albumin) deficit ×0.8 교정이 먼저(학습지).',['학습지 「칼슘 결핍 및 기타」 215쪽 문제 – 내용이 오늘 강의록 p.2(총칼슘·알부민 교정)·p.12(1st step)라 이 구역에 둠'],KJ),  # 학습지 215쪽
# ── 고칼슘혈증 – 다음 검사 PTH ──
(S,'ca-pth',2023,'객8','20세 여자 환자가 건강검진상 혈중 칼슘 11.5mg/dL (참고치, 8.7~10.2), phosphorus 2.1 mg/dL (참고치, 2.5~4.3), creatinine 0.9 mg/dL (참고치, 0.5~1.4) 소견이 보였다. 과거력상 요로결석으로 치료를 받은 적이 있다고 하였다. 원인의 감별을 위해 다음단계 혈액검사로 가장 적절한 것은?',
 ['PTH','Calcitonin','25(OH)VitD','CaSR(칼슘수용체)돌연변이 분석','PTHrP'],
 [1],'정답 ① – mild hypercalcemia(요로결석) → 진단적 접근 total Ca·albumin → 병력 → PTH 순서. '+_PTHN,[],PJ),  # 학습지 181쪽
(S,'ca-pth',2022,'객15','65세 남자가 호흡곤란을 주소로 내원하여 실시한 혈액검사 결과가 아래와 같다.(중간에 뭐가 있었는지 기억이 안납니다 죄송합니다.) 감별진단을 위한 다음 단계 검사는?\n칼슘 12.3 mg/dL (참고치, 8.7-10.2)\ncreatine 1.1mg/dL (참고치, 0.5-1.4)',
 ['Serum 25(OH) vitamin D','Serum 1,25(OH) vitamin D','Serum PTH','Serum PTHrP','24h urinary calcium'],
 [3],'정답 ③ – 킹야. 고칼슘혈증 확인 후 PTH로 일차성 부갑상선 기능 항진증인지 감별(학습지). '+_PTHN,['문제 가운데 일부가 복원되지 않음(학습지 원문 「중간에 뭐가 있었는지 기억이 안납니다」)'],PJ),  # 학습지 182–183쪽
(S,'ca-pth',2021,'객15','65세 남자가 호흡곤란을 주소로 내원하여 실시한 혈액검사 결과가 아래와 같다. Chest X-ray상 좌상엽에 3cm의 종괴 음영이 보였다. 감별진단을 위한 다음 단계 검사는?\n칼슘 12.7 mg/dL (참고치, 8.7-10.2),\ncreatinine 1.2mg/dL (참고치, 0.5-1.4)',
 ['Serum 25(OH)vitamin D','Serum 1,25(OH)vitamin D','Serum PTH','Serum PTHrP','24시간 urinary calcium'],
 [3],'정답 ③ – 폐 종괴가 있어도 PTH level을 모르므로 다음은 serum PTH, PTH가 억제돼 있으면 그때 PTHrP(학습지). '+_PTHN,[],PJ),  # 학습지 183쪽
(S,'ca-pth',2018,'객13','78세 남자가 호흡곤란을 주소로 내원하여 실시한 혈중 calcium 13.0 mg/dL (참고치, 8.7-10.2), creatinine 1.3 mg/dL 이었다. Chest X-ray상 우상엽에 무기폐 소견이 보였다. 다음 단계 검사는?',
 ['Serum PTH','Serum PTHrP','Serum 25(OH)vitamin D','Serum 1,25(OH)vitamin D','24시간 urinary calcium'],
 [1],'정답 ① – 고칼슘혈증 확인 → 병력 → PTH. PTHrP는 PTH가 낮을 때(학습지). '+_PTHN,[],PJ),  # 학습지 186쪽
(S,'ca-pth',2011,'객26','45세 여자환자가 식욕감퇴와 피곤을 주증상으로 내원하였다. 검사에서 칼슘 11mg/dl 로 측정되었고, 재검사에서 칼슘 12mg/dl, 알부민 4g/dl 이었다. 이 환자에서 원인감별을 위해 다음 단계로 시행해야하는 검사는?',
 ['흉부 X-ray','골주사영상 (bone scan)','부갑상샘호르몬','25(OH)D','혈청크레아티닌'],
 [3],'정답 ③ – PTH high / PTH low로 감별(학습지, 해리슨 figure).',[],KJ),  # 학습지 197쪽
# ── PTH 억제 + 고형암 → PTHrP ──
(S,'ca-pthrp',2020,'객15','45세 남자가 기침과 호흡곤란으로 내원하여 우측폐의 squamous cell carcinoma stage 2를 진단받고 수술예정이다. 혈액검사 결과가 아래와 같다. 원인으로 가장 의심되는 것은?\ncalcium 12.8mg/dL (참고치, 8.7-10.2)\ncreatinine 1.1mg/dL',
 ['25(OH)vitamin D 생성 증가','1,25(OH)vitamin D 생성 증가','부갑상선의 PTH 생성 증가','Ectopic PTH 생성 증가','PTH-related protein (PTHrP) 생성증가'],
 [5],'정답 ⑤ – 악성종양 고칼슘혈증은 humoral(PTHrP)이 more common, 폐 squamous cell carcinoma >> small cell·adeno(학습지, 강의록 p.10).',[],PJ),  # 학습지 184쪽
(S,'ca-pthrp',2013,'객30','60세 남자환자가 의식장애로 응급실로 내원하였다. 환자는 폐 편평세포암이었고 골전이는 없었다. 혈액검사 소견이 다음과 같을 때, 원인을 찾기 위해 다음으로 시행해야 할 검사는 무엇인가?\n칼슘 13.5 mg/dl, PTH 8 mg/dl (10-60 mg/dl)',
 ['25(OH) vitamin D3','경부 초음파','PTHrP','부갑상샘 조직검사','골수검사'],
 [3],'정답 ③ – 억제된 PTH → 부갑상샘보다 악성종양 관련 고칼슘혈증 → PTHrP 측정(학습지).',[],KJ),  # 학습지 194쪽
(S,'ca-pthrp',2011,'객24','62세 남자가 폐암(편평세포암종)으로 진단 받고 치료중 의식장애로 응급실로 내원하였다. 내원시 혈청 총 칼슘농도는 15 mg/dL 였고 PTH 농도는 12 pg/mL (참고치 : 15~65) 였다. 골전이 소견은 없었다. 이 환자에서 고칼슘혈증을 초래한 원인을 찾기 위해 다음으로 시행해야 할 검사는?',
 ['25(OH) vitamin D3','경부 초음파 검사','부갑상샘 조직 검사','PTHrP','골수검사'],
 [4],'정답 ④ – 급성·PTH 낮음 → malignancy, PTHrP assay(학습지).',[],KJ),  # 학습지 196–197쪽
# ── 칼슘↑·PTH↓ 진단(p.13 그림) ──
(S,'ca-lowpth',2017,'객31','최근 심한 허약감 및 체중감소를 주소로 내원한 72세 남자의 검사 소견이 아래와 같다. 가장 의심되는 질환은?\n혈액 :\nCalcium 12.5 mg/dL (참고치, 8.7-10.2),\n부갑상선 호르몬치 1.5 pg/ml (참고치, 8-51)',
 ['Parathyroid adenoma','Parathyroid carcinoma','Osteomalacia','Chronic kidney disease','Malignancy-associated hypercalcemia'],
 [5],'정답 ⑤ – 칼슘↑·PTH↓ = tumor hypercalcemia. 학습지: 「수업시간에도 강조하신 티야 그림」(강의록 p.13).',[],PJ),  # 학습지 188쪽
(S,'ca-lowpth',2016,'객32','혈액 검사결과가 아래와 같을 때 가장 의심되는 질환은?\n혈액 :\nCalcium 11.5 mg/dL (참고치, 8.7-10.2),\n부갑상선 호르몬치 4 pg/ml (참고치, 8-51)',
 ['Parathyroid adenoma','Parathyroid carcinoma','Osteomalacia','Chronic kidney disease','Malignancy-associated hypercalcemia'],
 [5],'정답 ⑤ – 칼슘↑·PTH↓ = tumor hypercalcemia(학습지 「티야 그림」).',[],PJ),  # 학습지 189쪽
(S,'ca-lowpth',2014,'객41','다음 소견으로 의심되는 질환은?\nCa 11.5 mg/dl (8.7 - 10.2 mg/dl)\niPTH 4 pg/ml (8 - 51 pg/ml)',
 ['FHH (가족성 저칼슘뇨성 고칼슘혈증)','Osteomalacia','Malignancy associated hypercalcemia','MEN2B','Chronic renal failure'],
 [3],'정답 ③ – 칼슘↑·PTH↓ = tumor hypercalcemia(학습지 「티야 그림」).',[],'박지현(김지혜)'),  # 학습지 192쪽
# ── 칼슘↑·PTH↑ ──
(S,'ca-highpth',2023,'객9','35세 남성이 검진상 혈중 칼슘상승소견으로 내원하여 실시한 혈액검사이다. 다음 소견과 가장 관련성이 높은 것은?\n혈액 : 총칼슘 11.8mg/dL ( 참고치, 8.7-10.2 ),\nAlbumin 4.0g/dL,\n혈액요소질소 11mg/dL ( 참고치, 6-20 ),\n크레아티닌 0.8mg/dL ( 참고치, 0.5-1.4 ),\n크레아티닌 0.8mg/dL ( 참고치, 0.5-1.4 ), PTH 250 pg/ml ( 참고치, 8-51 ),\n25(OH) Vit D 30 ng/ml',
 ['사르코이드증 ( Sarcoidosis )','비타민 D 중독증','악성종양','이차성 부갑상선 항진증','다발성 내분비 종양 1형'],
 [5],'정답 ⑤ – 칼슘↑·PTH↑ = 일차성 부갑상선기능항진증 → 보기 중 MEN 1. 25(OH)D 30 정상, 악성종양은 PTH 낮음, 이차성은 칼슘이 낮음(학습지).',['학습지 원문에 「크레아티닌」 줄이 두 번 찍혀 있음(그대로 둠)'],PJ),  # 학습지 181–182쪽
(S,'ca-highpth',2021,'객19','30세 남자가 건강검진에서 발견된 고칼슘혈증에 대한 추가검사 결과들이다. 가족력상 형이 갑상선암으로 작년에 수술을 받았다. 환자의 혈액 검사 결과에서 고려되는 유전자 이상 검사는?\nSodium 140 meq/dL (참고치, 135-150)\nPotassium 4.5 meq/dL (참고치, 3.5-5.5)\nAlbumin 4.0 g/dL (참고치, 3.5-5.3)\nCalcium 11.8 mg/dL (참고치, 8.7-10.2)\nPhosphorus 2.3 mg/dL (참고치, 2.5-4.3)\nCreatinine 0.9 mg/dL (참고치, 0.5-1.4)\nPTH 150 pg/ml (참고치, 8-51)\nCalcitonin 180pg/mL (참고치, <10)',
 ['MENIN','PRAD-1','HRPT2','RET protooncogene','Rb gene'],
 [4],'정답 ④ – 고칼슘·저인산·PTH↑(일차성 부갑상선 기능 항진증) + 칼시토닌↑·형의 갑상선암(MTC) → MEN2 → RET(학습지).',['학습지 해설이 「갑상선 기능 항진증」이라고 쓴 곳은 부갑상선 기능 항진증의 오기로 보임'],PJ),  # 학습지 183–184쪽
(S,'ca-highpth',2012,'객50','60세 남자 환자가 오심, 구토 증상을 주소로 내원하였다. 시행한 검사에서 칼슘 13.5 mg/dL, PTH 115 mg/dL (참고치: 10-60 mg/dL) 이었다. 가능성이 있는 원인을 2가지 고르시오.',
 ['부갑상샘 선종','폐암 (편평상피세포암)','Sarcoidosis','만성신부전','갑상샘기능항진증','Thiazide 복용','Vitamin D 중독','다발성 골수종'],
 [1,4],'정답 ①④ – 칼슘·PTH 모두 높음 → 일차성 HPT(선종·MEN), 신부전 관련 severe secondary HPT. 나머지는 PTH가 낮은 원인(학습지).',['복수정답(2가지) – 둘 다 골라야 정답'],KJ),  # 학습지 195–196쪽
# ── 원인 분류 ──
(S,'ca-cause',2019,'객20','Bone resorption을 증가시켜 고칼슘혈증을 유발할 수 있는 원인 중 가장 거리가 먼 것은?',
 ['primary hyperparathyroidism','Thyrotoxicosis','Immobilization','Thiazide diuretics','Lung의 squamous cell carcinoma에 동반된 hypercalcemia'],
 [4],'정답 ④ – 나머지(primary HPT, malignancy, thyrotoxicosis, immobilization)는 골흡수 증가로 고칼슘혈증. 티아지드는 신장 칼슘 재흡수를 늘려 배설을 줄임(학습지 – 「강의록에 따로 구분되어 나오지 않으니 인터넷 검색」).',['강의록 p.11은 티아지드를 「높은 골교체율 관련」에 넣었지만, 교수님이 학생 질문에 답하면서(STT 12/17 4교시 00:03–01:01) 티아지드가 직접 골흡수를 늘리는 건 아니고 보통 용량으론 그런 효과를 기대하기 어렵다, 일반적이지 않은 상황을 이론적으로 넣은 것이라고 정리 → 학습지 답 ④ 그대로'],PJ),  # 학습지 185–186쪽
(S,'ca-cause',2015,'객24','높은 골교체율 (high bone turnover)과 관련된 고칼슘혈증의 원인으로 가장 적합한 것은?',
 ['Vitamin D deficiency','Immobilization','Aluminum intoxication','Milk-alkali syndrome','Lithium therapy'],
 [2],'정답 ② – 높은 골교체율 관련: 갑상선기능항진증, 부동(spinal cord injury), 티아지드, 비타민 A 중독. 알루미늄·milk-alkali는 신부전 관련, 리튬은 PTH 관련, 비타민 D 결핍은 저칼슘혈증(학습지). 교수님: 원인으로 PTH 관련·악성종양 관련·높은 골교체율 관련을 알고 있으라(학습지).',[],PJ),  # 학습지 190–191쪽
# ── 치료: 가장 먼저 = 수분 공급 ──
(S,'ca-hydr',2025,'객50','61세 여자가 하루 전부터 기운이 없고 속이 메스꺼운 증상을 주소로 내원하여 실시한 혈액검사이다. 혈압은 110/60 mmHg, 심박수는 110회/분, 체온은 36.8도였다. 아래의 치료법들 중 가장 우선으로 투여돼야 할 것은?\n'+_LAB50,
 ['Denosumab','Glucocorticoid','Zoledronate','Thiazide diuretics','0.9% saline'],
 [5],'정답 ⑤ – 매년 출제되는 킹야. 칼슘 15 이상 severe → 수분 보충 후 loop diuretics, IV bisphosphonate·SC denosumab. 가장 먼저는 0.9% saline 수분 보충(학습지). '+_HYD,[],PJ),  # 학습지 181쪽
(S,'ca-hydr',2022,'객17','35세 여자가 하루 전부터 악화된 구역, 구토, 변비 증상을 주소로 내원하여 실시한 혈액 검사이다. 혈압은 110/60mmHg, 심박수는 110회/분, 체온은 36.5도였다. 가장 먼저 해야 할 치료는?\n'+_LAB17,
 ['Pamidronate','Denosumab','Zoledronate','Glucocorticoid','Saline hydration'],
 [5],'정답 ⑤ – 고칼슘혈증은 renal concentrating ability 저하로 탈수 상태로 옴 → 가장 먼저 saline hydration(학습지). '+_HYD,[],PJ),  # 학습지 183쪽
(S,'ca-hydr',2020,'객16','56세 남자가 하루 전부터 악화된 구역, 구토, 변비 증상을 주소로 내원하여 실시한 혈액 검사이다. 혈압은 110/60 mmHg, 심박수는 110회/분, 체온은 36.5도였다. 가장 빠른 효과를 나타내는 것은?\n'+_LAB17.replace('Albumin 4.0 g/dL (참고치, 3.5-5.3)','Albumin 4.0 g/dL (참고치,3.5-5.3)').replace('Creatinine 2.0mg/dL','Creatinine 2.0 mg/dL'),
 ['Normal saline plus loop diuretics','Pamidronate','Denosumab','Zoledronade','Glucocorticoid'],
 [1],'정답 ① – Table(강의록 p.20) forced diuresis: saline plus loop diuretics의 장점 rapid action. 칼시토닌도 빠르지만 보조요법(학습지). '+_HYD,[],PJ),  # 학습지 184–185쪽
(S,'ca-hydr',2019,'객19','70세 여성이 탈수와 confusion을 주소로 입원하였다. 증상은 수일 전부터 발생하여 점차 악화되었다고 하였다. 과거력상 2년 전 lung cancer를 진단받고 폐의 우상엽 절제술을 받았으며, 수술 후 lymph node 양성소견으로 chemotherapy를 받은 후 정기관찰 중이었다. 흉부 X-ray상 우하엽 폐의 감소된 ventilation 소견이 관찰되었다. 검사소견이 아래와 같을 때 가장 먼저 해야 할 치료는?\n혈액:\nNa + 149 meq/dL (참고치, 135-150)\nK + 4.5 meq/dL (참고치, 3.5-5.5)\n알부민 4.0 g/d (참고치, 3.5-5.3)\ncalcium 13.8 mg/dL (참고치, 8.7-10.2)\nphosphorus 3.0 mg/dL (참고치, 2.5-4.3)\ncreatinine 2.0 mg/dL PTH 3 pg/ml (참고치, 8-51),\n25(OH)vitD 36 ng/ml',
 ['Rehydration','Zoledronate','Denosumab','Furosemide','Glucocorticoid'],
 [1],'정답 ① – 종양에 의한 intermediate hypercalcemia, 치료는 일단 rehydration(학습지). '+_HYD,[],PJ),  # 학습지 185쪽
(S,'ca-hydr',2015,'객25','혈중 calcium 14.5mg/dl (참고치: 8.7~10.2)로 내원한 환자의 칼슘 상승을 교정하기 위한 치료 중 가장 빠르게 작용을 시작하는 것은?',
 ['Glucocorticoid','Bisphosphonate','Calcitonin','Oral phosphate','Saline hydration'],
 [5],'정답 ⑤ – 가장 먼저 수액요법, Table 424-4 onset of action hours·rapid action → saline hydration(정확히는 forced diuresis)(학습지). '+_HYD,['🔎 강의록 p.20 표에는 칼시토닌도 onset 「Hours」 – 학습지 답 ⑤ 그대로(교수님 STT 5교시 22:39 「hydration은 무조건 시작하는 1번 치료」, 칼시토닌은 보조·최근 잘 안 씀 26:18)'],PJ),  # 학습지 191쪽
(S,'ca-hydr',2013,'객29','33세 여자가 구토, 어지러움증, 근육쇠약, 의식저하를 주소로 내원하였다. 검사 결과로 Na/K/Cl 140/4.1/108 meq/L, 칼슘 16mg/dl, 인 1.9mg/dl, 단백질/알부민 7.4/4.5 g/dl, 혈액요소질소 10mg/dl, 크레아티닌 1.1mg/dl 이었다.\n가장 빠르게 혈청 칼슘을 감소시킬 수 있는 방법은?',
 ['비스포스페이트 정주','스테로이드 정주','Sod. bicarbonate 투여','인슐린, 포도당 투여','0.9% 생리식염수 정주'],
 [5],'정답 ⑤ – 가장 먼저·가장 중요한 치료는 수분공급(2–3일에 3–6 L 생리식염수)(학습지).',[],KJ),  # 학습지 193–194쪽
(S,'ca-hydr',2011,'객21','33세 여자가 오심, 구토와 의식이 혼미해져 응급실로 내원하였다. Na/K/CL 140/4.1/108 meq/L, 칼슘 19mg/dL, Ca2+ 9.46mg/dL, 인 1.7mg/dL, 단백질, 알부민 7.4/ 4.5g/dL, 혈액 요소 질소 10mg/dL, 크레아티닌 1.1mg/dL 이었다. 가장 우선적으로 해야할 치료는?',
 ['칼시토닌 투여','0.9% 생리식염수 정주 투여','Furosemide 투여','Calcitrol 투여','스테로이드 투여'],
 [2],'정답 ② – 심한 고칼슘혈증 → 루프 이뇨제에 앞서 수분 공급부터(학습지).',['학습지 원문에 칼슘 수치가 두 개(칼슘 19, Ca2+ 9.46) – 복원 오류로 보임(학습지 해설)'],KJ),  # 학습지 196쪽
(S,'ca-hydr',2012,'객49','Ca2+가 16mg/dl이였던 고칼슘혈증의 환자에서 치료에서 중요한 것을 고르는 R형 문제였습니다.\n(2가지)',
 [],[],'정답: 수분공급(생리식염수), 루프이뇨제(furosemide). 학습지 추정 보기 – 1. calcitonin 2. 0.9% 생리식염수 정주 3. calcitriol 4. bisphosphate 5. furosemide 6. 스테로이드 7. aspirin.',['주관식(R형, 보기 복원 안 됨) – 학습지 정답: 수분공급·루프이뇨제'],KJ),  # 학습지 195쪽
# ── 치료 약제 ──
(S,'ca-drug',2023,'객12','68세 남자가 하루 전부터 악화된 호흡곤란을 주소로 내원하여 실시한 혈액검사이다. 혈압은 100/60mmHg, 심박수는 110회/분, 체온은 36.8도였다. Chest CT 상 우폐 상엽의 무기폐(atelectasis) 소견이 있었다. 가장 적절한 치료로 묶인 것은?\nSodium 145 meq/dL (참고치 135-150), Potassium 4.5 meq/dL (참고치 3.5-5.5), Albumin 4.0g/dL (참고치 3.5-5.3), Calcium 15.2mg/dL (참고치 8.7-10.2), Phosphorus 1.8mg/dL (참고치 2.5-4.3), Creatinine 1.3mg/dL (참고치 0.5-1.4), PTH 0.6 pg/mL (참고치 8-51)',
 ['식염수 정맥투여, Calcitonin 정맥투여','식염수 정맥투여, Bisphosphonate 정맥투여','이뇨제 정맥투여, Bisphosphonate 정맥투여','이뇨제 정맥투여, Denosumab 피하투여','식염수 정맥투여, Glucocorticoid 정맥투여'],
 [2],'정답 ② – severe hypercalcemia는 IV bisphosphonate 또는 SC denosumab + 수분 공급 후 이뇨제. 이뇨제는 수분 공급 뒤라 제외(학습지). '+_HYD,[],PJ),  # 학습지 182쪽
(S,'ca-drug',2018,'객18','66세 여자가 최근 이틀간 악화된 다뇨와 구토를 주소로 응급실에 내원하였다. 내원시 혈압은 110/60mHg, 심박수는 105회/분, 체온은 36.8도였다. 내원 즉시 실시한 혈액검사상 아래와 같은 소견을 보여 즉각적인 intravenous hydration을 실시하였다. 다음 단계 치료로써 고려되는 가장 적절한 약제를 하나 고르시오.\nTotal calcium 15 mg/dL (참고치, 8.7-10.2)\nphosphorus 2.0mg/dL (참고치, 2.5-4.3)\nBun 22 mg/dL, Cr 1.4 mg/dL',
 ['dexamethasone','calcitonin','dialysis','cinacalcet','zoledronate'],
 [5],'정답 ⑤ – 수분 공급 다음은 강력·장기 작용 골흡수 억제제 bisphosphonate(zoledronate, 1–2일 발현). 칼시토닌은 빠르지만 금방 효과가 사라지는 보조, 당질코르티코이드는 혈액종양·비타민 D 중독·육아종, 투석은 불응·신부전(학습지).',[],PJ),  # 학습지 187쪽
(S,'ca-drug',2016,'객34','고칼슘혈증(14.5 mg/dl, 참고치 : 8.7-10.2)으로 내원한 환자의 칼슘 상승을 교정하기 위한 방법 중 작용이 1~2일 내로 발현되면서 3주 이상 지속되는 약제는?',
 ['Zoledronate','Calcitonin','Loop diuretics','Saline hydration','Dialysis'],
 [1],'정답 ① – 비스포스포네이트(zoledronate) 1–2일 작용 발현, 강력한 효과(학습지, 해리슨 table).',[],PJ),  # 학습지 189쪽
(S,'ca-drug',2017,'객32','56세 남자가 일주일 전부터 시작된 구역, 구토, 변비 증상을 주소로 내원하였다. 혈압은 120/80mHg, 심박수는 95회/분, 체온은 36.8도였다. 혈액검사 결과가 아래와 같을 때 치료제로 적절하지 않은 것은?\nNa+ 138meq/dL, K+ 4.5 meq/dL\nCa 13.9 mg/dL (참고치, 8.7-10.2)\nP 2.0 mg/dL (참고치, 2.5-4.3)\nBun 22 mg/dL, Cr 1.5 mg/dL',
 ['Fluid replacement','Thiazide diuretics','Bisphosphonate','Glucocorticoid','Calcitonin'],
 [2],'정답 ② – thiazide를 제외한 나머지는 고칼슘혈증 치료(학습지).',[],PJ),  # 학습지 188–189쪽
(S,'ca-drug',2014,'객42','고칼슘혈증 치료제로 고려되지 않는 약제는?',
 ['Glucocorticoid','Bisphosphonate','Calcitonin','Thiazide diuretics','Fluid replacement'],
 [4],'정답 ④ – 모두 고칼슘혈증 치료제지만 thiazide는 아님, loop diuretics를 써야 함(학습지).',[],PJ),  # 학습지 192–193쪽
]
