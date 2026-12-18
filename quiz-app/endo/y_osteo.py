# 야마(기출) – 학습지 「2026 내분비대사학 학습지_최종」 단원 「골다공증」 231–250쪽(박지현; 231쪽 = 단원 표지, 251쪽 = 다음 단원 표지, 252쪽 빈 쪽).
# 원문·정답 그대로(231–250쪽 본문 전부 읽음, 쪽 이미지 248 확인). 쪽 머리말이 「부갑상선 기능항진증」으로 잘못 찍힌 쪽(232–238)도 내용은 골다공증.
# 올해 12/17 4교시(24번 강의록 p.2–23, STT 4교시 01:58–46:45 + 3교시 46:07–50:15)에서 다룬 내용 → 구역 osteo(q23_osteo).
# 12/17에 안 한 p.24–30(teriparatide·abaloparatide·romosozumab·sequence·GIO)이 정답 근거인 문제 6개 → 12/18 3교시(STT 01:53–18:24)에 수업해서 y_osteo_later.py 에서 이 파일 끝(osteo-anab·osteo-gio·osteo-pth)으로 옮김.
# 다른 곳으로: 2018 객17(부갑상선기능항진증 DXA) → y_hypoca hypoca-mon · 2012 객46(부갑상선기능항진증) → 이미 y_hpth hpth-surg 2012 에 있음(넣지 않음).
S='osteo'
PJ='박지현'
_STOP='강의록 p.23: denosumab 중단 시 rebound increase in bone turnover/accelerated bone loss → multiple vertebral Fxs(to stop denosumab, temporary use of bisphosphonate). 교수님(STT 4교시 약 45:47): 반드시 순차적으로 비스포스포네이트(지금은 졸레드로네이트) – 안 하면 죄.'
_MRK='강의록 p.15: CTX = preferred bone resorption marker / antiresorptive agents, P1NP·osteocalcin = preferred bone formation marker / teriparatide, 치료 전·후 3–6개월.'
_DXA='강의록 p.10: DXA = standard(areal density), bony spur(osteoarthritis) → falsely increased BMD, ultrasound = screening.'
Y=[
# ── Denosumab 중단(osteo-stop) ──
(S,'osteo-stop',2023,'객17','81세 여성이 골밀도 검사(DXA) 에서 spine -4.0, femur –3.5의 T-score 소견과 plain x-ray 상 요추 3번 압박골절소견을 보여 최근 3년간 연 2회 denosumab 피하주사를 투여받았다. 내원 시 골밀도 검사상 spine -1.2, femur -1.5의 T-score 소견을 보여 denosumab 투여를 중단하고 관찰하려고 한다. 약제 중단 시 가장 적절한 조치는?',
 ['관찰','raloxifen 경구 투여','teriparatide 피하 투여','zoledronate 정맥 투여','1. 25(OH) vitD 경구 투여'],
 [4],'정답 ④ – denosumab 중단 시 골교체 반등 → bisphosphonate(zoledronic acid 1회 주입)로 예방(학습지: 킹킹야). '+_STOP,[],PJ),  # 학습지 233쪽
(S,'osteo-stop',2022,'객21','76세 여자가 골밀도 검사(DXA)에서 spine –3.8, femur –3.5의 T-score 소견 및 Plain X-ray상 요추 한 곳에 무증상 압박골절이 보였다. 이어 denosumab을 연 2회 3년간 피하주사 하였다. 3년 후 추적한 골밀도 검사에서 spine –1.5, femur –1.5의 T-score 소견을 보여 약제를 중단하려고 한다. 약제 중단 후 가장 적절한 조치는?',
 ['1년 후 골밀도 추적검사','1,25-OH VitD','Zoledronate 투여','Teriparatide 투여','Romosozumab 투여'],
 [3],'정답 ③ – denosumab 중단 시 bisphosphonate(zoledronate)(학습지: 수업 중 강조한 티야). '+_STOP,[],PJ),  # 학습지 234쪽
(S,'osteo-stop',2021,'객21','70세 남자가 전립선암으로 남성호르몬 차단요법을 받는 중 실시한 골밀도 검사(DXA)에서 spine -3.8, femur -3.5의 T-score 소견 및 Plain X-ray상 요추 한 곳에 무증상 압박골절이 보였다. 이어 denosumab을 연 2회 3년간 피하주사 하였다. 3년 후 추적한 골밀도 검사에서 spine -1.5, femur -1.5의 T-score 소견을 보여 약제를 중단하려고 한다. 약제 중단 후 가장 적절한 조치는?',
 ['1년 후 골밀도 추적검사','1,25(OH)vitD','Bisphosphonate 투여','Teriparatide 투여','Romosozumab 투여'],
 [3],'정답 ③ – denosumab 중단 → rebound increase in bone turnover → bisphosphonate 일시 사용(학습지). '+_STOP,[],PJ),  # 학습지 235–236쪽
(S,'osteo-stop',2018,'객16','70세 남성이 전립선암으로 남성 호르몬 차단 요법을 받는 중 실시한 2년 전 골밀도 검사에서 spine -2.9, femur -2.5의 T-score 소견 및 Plain X-ray 상 흉추 두 곳에 무증상 압박 골절 소견이 있었다. 이어 연 2회 Denosumab 피하 주사를 시작하였다. 2년 후 추적한 골밀도 검사 상 spine -1.5, femur -1.3의 T-score 소견을 보여 약제를 중단 하려고 한다. 약제 중단과 함께 투여할 수 있는 가장 적절한 약물은?',
 ['1,25(OH)vitD','Calcitonin','Bisphosphonate','Teriparatide','Romosozumab'],
 [3],'정답 ③ – GnRH agonist 치료 중인 전립선암 남성 = denosumab 적응증, 중단 시 반등 골소실 → bisphosphonate(학습지: 당시 이의제기 문제). '+_STOP,[],PJ),  # 학습지 239–240쪽
# ── 치료 약제(osteo-drug) ──
(S,'osteo-drug',2023,'객18','다음은 골다공증 치료 약제들에 대한 내용이다. 적절하지 않은 내용은?',
 ['Raloxifene은 척추골절의 위험도를 감소시킨다.','Bisphosphonate 치료는 serum propeptide of type I procollagen을 감소시킨다.','Bisphosphonate 치료는 serum cross-linked C-telopeptide를 증가시킨다.','Romosozumab은 bone formation은 증가시키고 bone resorption은 감소시킨다.','Teriparatide는 bone formation 및 bone resorption을 증가시킨다.'],
 [3],'정답 ③ – bisphosphonate는 골흡수를 줄여 흡수 표지자 CTX를 「감소」시킨다(학습지). '+_MRK,[],PJ),  # 학습지 233–234쪽
(S,'osteo-drug',2020,'객22','골다공증 치료제에 대한 설명으로 옳지 않은 것은?',
 ['Bisphosphonate는 파골세포수를 감소시키고 기능도 억제한다.','Atypical femur fracture가 발생한 경우 Teriparatide로 치료를 변경할 수 있다.','Denosumab은 치료종료 후 골흡수 억제효과가 지속된다.','Raloxifene은 estrogen수용체에 작용하는 골흡수 억제제이다.','Romosozumab은 골형성을 촉진한다.'],
 [3],'정답 ③ – denosumab은 끊으면 효과가 빨리 사라지고 골교체가 반등(학습지). '+_STOP,[],PJ),  # 학습지 237–238쪽
(S,'osteo-drug',2017,'객40','골다공증과 관련된 약제들 중 연결 내용이 적절치 않은 것은?',
 ['Estrogen-RANKL 생성 촉진','Raloxifen-hot flushes','Denosumab-vertebral & nonvertebral fracture 감소','Calcitonin-analgesic effect','Bisphosphonate-atypical femur Fx'],
 [1],'정답 ① – 에스트로겐은 조골세포의 paracrine 인자로 골흡수를 줄인다(OPG 생성 증가 등) – RANKL 생성 「촉진」은 틀림(학습지). 강의록 p.6·18·19·21·23.',[],PJ),  # 학습지 241쪽
(S,'osteo-drug',2016,'객40','골다공증 치료제와 관련 내용들 중 관련성이 없는 연결을 하나 고르시오.',
 ['Bisphosphonate - Osteoclast apoptosis','Raloxifene - Nonvertebral fracture 예방','Denosumab - RANKL','Teriparatide (PTH[1-34]) - 최대 2년의 치료기간','Strontium - Bone resorption과 formation의 dissociation'],
 [2],'정답 ② – raloxifene은 척추 골절만 30–50% 감소, 비척추 골절 자료 없음(학습지). 강의록 p.19.',['④ teriparatide·⑤ strontium은 12/17 수업 범위 밖(teriparatide는 p.24, 12/18 3교시 수업; strontium은 올해 강의록에 없음)'],PJ),  # 학습지 242쪽
(S,'osteo-drug',2015,'객33','다음 골다공증 치료약제 중 옳지 않은 것은?',
 ['Bisphosphonate : 식도 irritation','Raloxifene : hot flushes','Denosumab : ONJ','Teriparatide : atypical femur fracture','Estrogen : thromboembolism'],
 [4],'정답 ④ – 비전형 대퇴골절은 bisphosphonate·denosumab의 부작용, teriparatide는 아님(학습지). 강의록 p.20·21·23.',[],PJ),  # 학습지 243쪽
(S,'osteo-drug',2012,'객47','골다공증 치료 약물 관련 설명이다. 다음 중 옳은 것을 모두 고르시오. (두 가지)',
 ['Bisphosphonate는 analgesic effect를 갖는다.','Denosumab은 osteoblast의 bone-forming효과를 증가시킨다.','Teriparatide는 5년 정도의 치료기간이 적절하다.','Raloxifene은 척추골절을 감소시킨다.','ONJ(osteonecrosis of the jaw)를 고려해야할 약물들 중 alendronate, denosumab이 포함된다.','폐경 후 여성의 estrogen replacement therapy는 thromboembolism의 발생을 감소시킨다.'],
 [4,5],'정답 ④⑤ – raloxifene 척추 골절 감소, ONJ는 alendronate·denosumab 모두. 진통 효과는 calcitonin, denosumab은 파골세포 억제, teriparatide 최대 2년, 에스트로겐은 혈전 증가(학습지). 강의록 p.18–23.',[],PJ),  # 학습지 247쪽
(S,'osteo-drug',2011,'객53','골다공증 치료에 대한 내용이다. 다음 중 맞는 것을 모두 고르시오.',
 ['1000mg 의 calcium salt 투여시 calcium carbonate 제제는 calcium citrate 제제에 비하여 elemental calcium 을 두 배 이 상 많이 포함하고 있다.','Vitamin D 의 요구량은 만성질환이나 노령 환자에서 감소한다.','Bisphosphonate 는 bone turnover 를 증가시키는 약물이다.','폐경 후 여성에서 estrogen 과 progesterone 병합 호르몬 요법은 deep vein thrombosis 의 위험도를 감소시켰다.','Raloxifene 은 breat tissue에서 tamoxifen 처럼 antagonist로 작용한다.','부갑상선 호르몬 주사요법은 치료 시작 후 5년 정도 지속한다.'],
 [1,3,5],'학습지 정답 ①③⑤ – ① carbonate 400 mg/g vs citrate 60 mg/300 mg, ③ 학습지 해설 「bone turnover는 증가(O)」, ⑤ raloxifene·tamoxifen 모두 유방에서 antagonist. ② 나이 들수록 요구량 증가, ④ 병합요법은 혈전 증가, ⑥ PTH 최대 2년. 올해 강의록 p.20은 bisphosphonate를 골흡수 억제제로 제시 – ansfix_osteo.py 참고.',[],PJ),  # 학습지 249–250쪽
# ── 초고위험군(osteo-vhigh) ──
(S,'osteo-vhigh',2025,'객55','다음 68세 여성의 소견 중 골절의 초고위험군 (Very high fracture risk) 에 해당하는 소견으로 가장 거리가 먼 것은?',
 ['8개월 전 거실에서 주저앉으면서 발생한 척추 압박 골절 병력이 있다.','골다공증 치료를 위해 1.5년 간 Bisphosphonate를 복용 중이었으나, 3개월 전 대퇴 경부 골절이 발생하였다.','류마티스 관절염으로 8개월 간 Glucocorticoid를 복용 중이다.','FRAX 평가를 통해 10년 내 주요 골다공증성 골절 확률이 25%이다.','요추 골밀도 검사상 T값이 -3.2이다.'],
 [4],'정답 ④ – 초고위험 기준은 FRAX 주요 골다공증성 골절 >30%(대퇴 >4.5%), 25%는 해당 안 됨(학습지). 강의록 p.16.',['③(당질코르티코이드 8개월 복용, 골절 언급 없음)도 강의록 p.16 기준 「골격에 해로운 약 복용 중 골절」과 글자 그대로는 맞지 않음 – ansfix_osteo.py 참고'],PJ),  # 학습지 232쪽
# ── 위험 약물(osteo-riskdrug) ──
(S,'osteo-riskdrug',2022,'객20','골절 및 골다공증의 위험성과 가장 관계가 먼 것은?',
 ['58세 남성이 호흡기질환으로 최근 3개월 동안 prednisolone 15mg을 매일 복용 중','27세 남성이 seizure로 phenytoin을 8년 전부터 복용 중','thiazid diuretic 복용중','50세 남성이 6년 전 신장이식을 받은 이후로 cyclosporine을 복용 중','65세 여성이 위식도 역류질환으로 2년 동안 omeprazole을 복용 중'],
 [3],'정답 ③ – 당질코르티코이드·항경련제·cyclosporine·PPI는 골다공증 위험 약물, thiazide는 아님(학습지: 2018년 문제에서 선지 하나만 바뀜). 강의록 p.9, STT 4교시 약 12:30.',[],PJ),  # 학습지 234쪽
(S,'osteo-riskdrug',2018,'객15','골다공증의 위험성과 가장 관계 없는 것은?',
 ['58세 남성이 호흡기질환으로 최근 3개월 동안 prednisolone 15mg을 매일 복용 중','60세 여성이 하시모토갑상선염에 의한 갑상선 기능저하증으로 thyroxine을 7년 전부터 복용중이며 정상 갑상선 기능을 유지','27세 남성이 Seizure로 phenytoin을 8년 전부터 복용 중','50세 남성이 6년 전 신장이식을 받은 이후로 cyclosporine을 복용 중','65세 여성이 위식도 역류질환으로 2년 동안 omeprazole을 복용 중'],
 [2],'정답 ② – 「과량」 thyroxine이 위험, 정상 갑상선 기능을 유지하는 대체 용량은 관계없음(학습지). 강의록 p.9.',[],PJ),  # 학습지 239쪽
# ── 높은 골교체율 고칼슘혈증(osteo-turnover) ──
(S,'osteo-turnover',2021,'객16','45세 여자가 무력감으로 내원하여 실시한 혈액 검사 결과가 아래와 같다. 칼슘상승의 원인으로 가장 거리가 먼 것은?\n*calcium 11.3mg/dl (참고치 8.7~10.2)\n*creatinine 1.0mg/dl (참고치 0.5~1.4)\n*cross linked C-telopeptide와 type 1 procollagen propeptide 상승',
 ['Aluminum intoxication','Vitamin K intoxicaton','Hyperthyroidism','Immobilization','Thiazides'],
 [1],'학습지 정답 ① – CTX·P1NP 상승 = 높은 골교체율 → 갑상선기능항진증·부동·티아지드·비타민 A 중독(18번 p.11). 크레아티닌 정상이라 신부전 연관 원인인 알루미늄 중독이 가장 멀다(학습지). '+_MRK,['② 「Vitamin K intoxication」도 18번 p.11 높은 골교체율 목록(비타민 A 중독)에 없음 – 복원 오기 가능성, ansfix_osteo.py 참고'],PJ),  # 학습지 235쪽
# ── 진단·Z-score(osteo-dx) ──
(S,'osteo-dx',2020,'객20','52세 여성이 건강 검진 시 실시한 Dual-energy X-ray absorptiometry(DXA) 검사 결과이다. 폐경은 2년 전이었다. 가장 적절한 설명은?\nDXA: lumbar spine T-값 -2.7, Z-값 -3.5\nFemur T-값 -2.6, Z-값 -3.2',
 ['폐경후 골다공증으로 진단하고 bisphosphonate 치료를 시작한다.','이차성 골다공증에 대한 검사를 진행한다.','칼슘과 비타민 투여를 하고 6개월 후 추적검사를 한다.','혈중 bone turnover marker들을 검사하여 골다공증을 확진한다.','골다공증의 식사요법과 운동요법을 실시한다.'],
 [2],'정답 ② – Z-score가 −2.0보다 낮으면 이차성 원인 검사(학습지: 시험 직후 교수님 정답지 ②, KMLE식이면 ①일 수도 – 이의제기 전 복원). 강의록 p.13(Z < −2.0 → secondary), p.15(Routine laboratory evaluation).',['학습지: 교수님 배포 정답지는 ②, 「KMLE대로 풀면 1번일 수도」 메모'],PJ),  # 학습지 236–237쪽
(S,'osteo-dx',2012,'객14','80세 할머니가 병원에 내원하셨다. 환자의 진단은?',
 ['Severe osteoporosis','Osteopenia without fracture of spine','Severe osteopenia with fracture of spine','Fracture of spine with osteopenia','Simple osteoporosis with fracture of spine'],
 [1],'정답 ① – 요추 L2–L4 평균 T −3.1로 골다공증, 압박골절이 있으면 severe osteoporosis(학습지, KMLE 문제 인용). 강의록 p.10 T-score 표·p.12.',['그림 문항 – DXA 결과지(학습지 248쪽)','학습지 해설 칸 번호가 「객21」로 적혀 있음(동화 KMLE 문제 참고)'],PJ),  # 학습지 248쪽
# ── 역학·위험(osteo-epi) ──
(S,'osteo-epi',2019,'객25','성인의 generalized osteoporosis와 관련된 설명이다. 옳지 않은 것은?',
 ['Hip fracture는 pulmonary thromboembolism의 위험을 증가시킨다.','Gonadotropin-releasing hormone agonist는 골다공증을 유발할 수 있다.','Smoking은 osteoblast 및 estrogen 대사에 영향을 준다.','FRAX(Fracture Risk Assessment)는 향후 5년 내 골절위험도를 평가하는 방법이다.','혈중 골흡수 표지자는 일중 변동이 있으며 음식섭취에도 영향을 받는다.'],
 [4],'정답 ④ – FRAX는 10년 내 골절 확률(학습지). 강의록 p.4(hip → DVT·PE), p.9(흡연), p.16(FRAX).',[],PJ),  # 학습지 238쪽
(S,'osteo-epi',2011,'주60','Deep vein thrombosis 및 pulmonary embolism의 위험도 증가와 직접적으로 관련되어 사망률을 증가 시키는 골다공증성 골절의 부위를 쓰시오.',
 [],[],'정답: hip(대퇴) – hip fractures are associated with a high incidence of DVT and PE(20–50%) and a mortality rate between 5 and 20% during the year after surgery. 강의록 p.4.',['주관식 – 학습지 정답 hip'],PJ),  # 학습지 250쪽
# ── DXA 부위(osteo-site) ──
(S,'osteo-site',2017,'객39','3년전 폐경이 된 54세 여자에서 DEXA 를 이용한 골밀도 측정시 골밀도 감소를 가장 민감하게 반영하는 부위는?',
 ['Radius','Femur','Lumbar spine','Calcaneus','Metacarpal'],
 [3],'정답 ③ – 요추는 해면골이 많아 폐경 초기 에스트로겐 결핍의 영향을 가장 먼저 받는다(학습지). 강의록 p.8(estrogen → trabecular bone, vertebral fracture mc early).',[],PJ),  # 학습지 241쪽
# ── 골교체 표지자(osteo-marker) ──
(S,'osteo-marker',2017,'객41','70세 여자가 골다공증 치료제를 약 3개월 동안 사용 중 내원하여 실시한 혈액 검사 결과가 아래와 같을 때 환자가 사용 중인 약제로써 가장 가능성이 높은 것은?\nCollagen type 1 cross-linked C-telopeptide 1342 pg/ml (참고치 : 104-1008)\nType 1 procolloagen (N-terminal) 120 ug/L (참고치 : 16-96)',
 ['PTH (1-34)','Estrogen','Raloxifene','Bisphosphonate','Denosumab'],
 [1],'정답 ① – 흡수(CTX)·형성(P1NP) 표지자가 모두 상승 → 흡수억제제가 아니라 골형성 촉진제(PTH)(학습지). '+_MRK,[],PJ),  # 학습지 241–242쪽
(S,'osteo-marker',2015,'객32','골다공증으로 Teriparatide (PTH[1-34])를 투여하는 환자에서 초기 치료반응을 보기위한 가장 적절한 뼈의 (표지자는?)',
 ['C-telopeptide','P1NP','Alkaline Phosphatase','RANKL','OPG (osteoprotegerin)'],
 [2],'정답 ② – P1NP·osteocalcin = preferred bone formation marker / teriparatide(학습지). '+_MRK,['문제 끝부분이 학습지 쪽 넘김에서 잘림 – 「…가장 적절한 뼈의 (표지자는?)」로 보완'],PJ),  # 학습지 242–243쪽
# ── 측정·표지자 진술(osteo-meas) ──
(S,'osteo-meas',2014,'객50','골다공증에 대한 설명으로 옳은 것은?',
 ['골밀도 측정에 가장 표준화된 방법은 computed tomography (CT) 이다.','Bony spur가 있는 경우 T-score값은 실제보다 낮게 측정된다.','Serum osteocalcin은 골형성 표지자이다.','골다공증성 골절 중 가장 mortality가 높은 골절 부위는 spine 이다.','골흡수 표지자인 C-telopeptide는 골다공증의 진단기준에 사용된다.'],
 [3],'정답 ③ – osteocalcin은 골형성 표지자(학습지). '+_DXA+' p.4 hip 사망률, p.15 표지자는 반응 평가용.',[],PJ),  # 학습지 244쪽
(S,'osteo-meas',2013,'객39','골다공증에 관련된 내용 중 옳은 것 두가지를 고르시오.',
 ['골밀도 측정의 가장 표준화된 방법은 dual-energy X-ray absortiometry (DXA)이다.','Bony spur가 있는 경우 T-score값은 실제보다 높게 측정된다.','Serum cross-linked C-telopeptide는 골형성표지자이다.','Osteomalacia가 동반된 경우 alkaline phosphatase가 감소한다.','골다공증 진단에 유효한 biochemical marker는 osteocalcin 이다.'],
 [1,5],'학습지 정답 ①⑤ – ① DXA 표준, ⑤ osteocalcin은 biochemical marker 중 하나. 학습지 해설은 ②를 「T-score가 높게 측정된다 하였으므로 오답」으로 풀이. 올해 강의록 p.10은 bony spur → falsely increased BMD(②도 맞는 말), p.15는 표지자를 진단이 아닌 반응 평가에 씀(⑤ 「진단에 유효」는 틀린 말) – ansfix_osteo.py 참고.',[],PJ),  # 학습지 245–246쪽
(S,'osteo-meas',2012,'객48','다음 중 골다공증의 역학 및 관련인자에 대한 설명이다. 옳은 것을 고르시오.',
 ['DXA상 second lumbar spine의 T-score가 –1.5인 경우 골다공증으로 진단할 수 있다.','골관절염 등으로 bony spur가 있는 경우 골밀도는 실제보다 높게 측정된다.','Aromatase inhibitor는 골밀도를 증가시킨다.','Serum cross-linked C-telopeptide는 bone formation marker이다.','흡연은 osteoblast에 직접 영향을 준다 .'],
 [2,5],'정답 ②⑤ – bony spur → falsely increased BMD, 흡연은 osteoblast에 직접 독성. ① −1.5는 저골량, ③ AI는 골소실 위험 약물, ④ CTX는 흡수 표지자(학습지). 강의록 p.9·10·15.',['학습지: 「옳은 것을 고르시오」지만 정답 두 개(②⑤)'],PJ),  # 학습지 247–248쪽
(S,'osteo-meas',2011,'객52','골다공증의 병인과 진단에 관련된 내용이다. 바른 것을 모두 고르시오.',
 ['골밀도 측정의 가장 표준화된 방법은 ultrasound 이다.','골관절염으로 인한 bony spur가 있는 경우 T-score값은 실제보다 낮게 측정된다.','Serum osteocalcin의 증가는 골흡수(bone absorptoion)의 표지자이다.','장기이식 후 사용하는 cyclosporine 이다 FK506같은 면역 억제제는 골소실과 관련된다.','3개월 이상의 glucocorticoid 치료를 계획하고 있다면 spine과 hip부위 모두에서 치료 전 골밀도를 측정한다.','갑상선 기능항진증이 있는 경우 bone specific alkaline phosphatase는 감소한다.'],
 [4,5],'정답 ④⑤ – 면역억제제(cyclosporine)는 골소실 위험 약물, 3개월 이상 당질코르티코이드 계획 시 척추·고관절 DXA(학습지). ① DXA가 표준, ② spur는 높게, ③ osteocalcin은 형성 표지자. 강의록 p.9·10·15, ⑤는 p.30 GIO(12/18 3교시 수업).',['⑤·⑥ 선지는 학습지 해설에 적힌 대로 복원(문제 쪽에서 잘림). ⑥은 학습지에도 「다시 확인」 메모'],PJ),  # 학습지 248–249쪽
# ── 병태생리(osteo-path) ──
(S,'osteo-path',2014,'객51','다음 중 골다공증의 병태생리에 대한 진술 중 옳지 않은 것을 고르시오.',
 ['글루코코르티코이드, anticonvulsant, aromatase inhibitor는 골다공증의 위험도를 증가시킨다.','쿠싱 증후군은 글루코코르티코이드에 의해서 그 위험도가 증가한다.','에스트로겐이 부족하게 되면 파골 세포가 증가하고 조골 세포가 감소한다.','프리드니손의 활용은 골다공증의 위험도를 증가시킨다.','글루코코르티코이드 활용시 1년 후부터 골다공증의 위험도가 증가한다.'],
 [5],'정답 ⑤ – 당질코르티코이드는 3개월 이상 장기 사용에서 위험이 커진다 – 1년 후부터는 틀림(학습지). 강의록 p.8(에스트로겐), p.9(약물), p.16(장기 당질코르티코이드).',['②–⑤ 선지는 학습지 해설에 적힌 대로 복원(문제 쪽에서 잘림)'],PJ),  # 학습지 244–245쪽
# ── 비전형 대퇴골절 뒤 약 선택(osteo-aff) ──
(S,'osteo-aff',2019,'객26','키 156cm 몸무게 50kg의 79세 여성이 최근 실시한 골밀도 검사에서 T-score가 spine -4.0 femur -4.2였고, Plain X-ray상 흉추 두 곳에 무증상 압박골절이 발견되어 왔다. 폐경은 50세경 되었고 내원 6개월 전까지 alendronate 제제를 5년간 복용하였으며, 이후 femur의 비전형 대퇴골절로 치료를 받은 기왕력이 있다. 이 환자의 골밀도에 대한 향후 치료로서 가장 적절하지 않은 것은?',
 ['Calcium and vitamin D','Romosuzumab','Denosumab','Abaloparatide','Teriparatide'],
 [3],'정답 ③ – 비전형 대퇴골절은 강력한 골흡수 억제제(bisphosphonate·denosumab)의 부작용 → denosumab은 부적절, 골형성 촉진제로 전환(학습지). 강의록 p.21·23.',['②④⑤(romosozumab·abaloparatide·teriparatide)는 p.24–26 – 12/18 3교시 수업'],PJ),  # 학습지 238–239쪽
# ── 12/18 3교시 수업(24번 p.24–30) – y_osteo_later.py 에서 옮김 ──
(S,'osteo-anab',2025,'객56','72세 여성이 골밀도 감소를 주소로 내원하였다. 한 달 전부터는 치과에서 임플란트 시술을 받고 있다. FRAX 평가를 통해 고관절 골절 10년 위험도가 8.9% 이다. 현재 가장 적절한 약물은?',
 ['Romosozumab','PTH(1-34) (teriparatide)','Raloxifene','Denosumab','Bisphosphonate'],
 [2],'정답 ② – 초고위험(대퇴 >4.5%) + 임플란트 시술 중 → ONJ 위험 약(denosumab·bisphosphonate·romosozumab) 배제, raloxifene은 70세 이상 금기 → teriparatide(학습지). 강의록 p.16·19·21·23 + p.24·26·28(12/18 3교시 수업).',[],PJ),  # 학습지 232–233쪽
(S,'osteo-anab',2022,'객22','다음 중 틀린 것은?',
 ['Raloxifene은 70대 이상에서는 권고하지 않는다.','Bisposphonate는 bone의 turnover를 감소시킨다.','Denosumab은 1년에 2번 피하주사 한다.','Teiparatine은 vetebral과 nonvertebral fracture를 감소시킨다.','Romosozumab은 골형성과 골흡수 모두 증가시킨다.'],
 [5],'정답 ⑤ – romosozumab은 골형성 증가·골흡수 감소(학습지). 강의록 p.26(12/18 3교시 수업).',[],PJ),  # 학습지 235쪽
(S,'osteo-anab',2021,'객22','골다공증 치료제와 관련 내용들 중 옳은 것은?',
 ['Romosozumab은 osteocyte에서 생성되는 sclerostin 작용을 억제하여 골형성을 촉진한다.','Raloxifene은 estrogen 수용체에 작용하여 폐경기 hot flashes를 호전시킨다.','Teriparatide는 glucocorticoid-induced osteoporosis에서 효과가 입증되지 않았다.','Bisphosphonate는 atypical femur fracture가 발생한 경우 증량한다.','Estrogen은 deep vein thrombosis가 동반된 환자에서 선호된다.'],
 [1],'정답 ① – romosozumab = sclerostin 억제 항체(학습지). 강의록 p.26·30(12/18 3교시 수업), p.19·21.',[],PJ),  # 학습지 236쪽
(S,'osteo-gio',2020,'객21','Cushing’s syndrome 환자의 골대사에 대한 설명으로 옳지 않은 것은?',
 ['조골세포의 기능이 억제된다.','조골세포의 세포사멸(apoptosis)이 증가한다.','소장에서 칼슘흡수가 감소된다.','신장에서 칼슘흡수가 감소한다.','Trabecular bone보다 cortical bone이 더 영향을 받는다.'],
 [5],'정답 ⑤ – 당질코르티코이드는 해면골을 더 침범(학습지). 강의록 p.30 GIO 기전(12/18 3교시 수업).',[],PJ),  # 학습지 237쪽
(S,'osteo-pth',2014,'객49','골다공증 치료약 중 PTJ(1-34)에 대한 설명이다. 옳은 것을 고르시오.',
 ['최대 5년 동안 사용할 수 있다.','Bone remodeling을 억제한다.','Bone formation에는 영향이 없다.','Osteonecrosis of the jaw를 고려해야 하는 약물이다.','Cortical bone의 양적 증가를 가져온다.'],
 [5],'정답 ⑤ – 학습지 해설: 2년 정도 사용은 피질골·해면골 모두 증가로 결론(논문 인용). 강의록 p.24(최대 2년, trabecular bone mass 증가 – 12/18 3교시 수업).',[],PJ),  # 학습지 243–244쪽
(S,'osteo-pth',2013,'객38','골다공증 치료약 중 PTH(1-34)에 대한 설명이다. 옳은 것을 두 개 고르시오.',
 ['장시간 skeleton에 retention된다.','최대 2년동안 사용할 수 있다.','Bone remodeling을 증가시킨다.','de novo bone formation에는 영향없다.','Osteonecrosis of the jaw (ONJ)를 고려해야하는 약물이다.','Cortical bone의 양적증가를 시킨다.'],
 [2,3],'정답 ②③ – 최대 2년, bone remodeling 증가(formation > resorption)(학습지). 강의록 p.24(12/18 3교시 수업).',[],PJ),  # 학습지 245쪽
]
