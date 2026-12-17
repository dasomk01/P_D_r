# 야마(기출) – 학습지 「2026 내분비대사학 학습지_최종」 단원 「칼슘 결핍 및 기타」 198–216쪽(박지현; 2011–2013 김지혜) + 「칼슘과 무기인 대사」 193쪽 2014 객44 + 「골다공증」 240–241쪽 2018 객17.
# 원문·정답 그대로(198–216쪽 본문 전부 읽음, 쪽 이미지 202·206·210·212–213 확인). 198쪽 = 단원 표지, 216쪽 = 빈 쪽.
# 이미 다른 구역에 있는 문제는 넣지 않음: 2014 객37(수술 뒤 저칼슘혈증 → y_hpth hpth-postop), 2011 객25(알부민 → y_ca ca-alb).
# 올해 12/17 3교시(23번 강의록 p.1–20, STT 04:13–45:11) 내용 → 구역 hypoca(q22_hypoca). 묶음은 주제 단위 – 같은 문제끼리는 yrep_hypoca.py RG.
S='hypoca'
PJ='박지현'; KJ='김지혜'
_TX='강의록 p.11–12: 급성 증상성 → IV calcium gluconate, 저마그네슘혈증 → 마그네슘 보충 / 만성(부갑상선기능저하) → 칼슘 + 비타민 D 또는 calcitriol, 소변 칼슘 모니터링, 혈청 칼슘 낮은 정상, 고칼슘뇨면 염분 제한 + thiazide.'
_DDX='강의록 p.11: 칼슘↓·인↑ = 부갑상선기능저하·PHP(CKD도) / 칼슘↓·인↓ = 비타민 D 없음·작용 장애 / PTH 낮음 = 부갑상선기능저하, PTH 높음 = 비타민 D 축.'
_VDT='강의록 p.15 TABLE 421-6: accelerated loss(barbiturates·phenytoin·rifampin, nephrotic syndrome) / impaired 25-OH(liver disease, isoniazid) / impaired 1α(hypoparathyroidism, ketoconazole, FGF23 excess – oncogenic osteomalacia·CKD) / target organ resistance(VDR mutation, phenytoin).'
_THY='갑상샘암으로 갑상샘 전적출술을 받은 환자가 손발연축과 근육통을 주소로 내원하였다. 전해질 검사상 칼슘 6.9mg/dL, 인 5.2mg/dL이었다. 알부민 4.1g/dL 크레아티닌 0.9mg/dL이었다.'
Y=[
# ── 급성 증상성 저칼슘혈증 치료(hypoca-acute) ──
(S,'hypoca-acute',2025,'객53','18세 남성이 경련으로 응급실에 내원하여 실시한 혈액 검사 소견이다. 가장 먼저 실시해야 하는 처치는?\nNa⁺ 138 mEq/dL, K⁺ 4.5 mEq/dL, Albumin 4.0g/dL, Calcium 5.1 mg/dL (참고치, 8.7-10.2), Phosphorus 5.5 mg/dL (참고치, 2.5-4.3), BUN 16 mg/dL, Creatinine 0.9 mg/dL, PTH 1 pg/mL (참고치, 8-51), Urinary calcium excretion 10 mg/24h (참고치 100-300)',
 ['Calcium 정맥투여','PTH 피하투여','Cholecalciferol 근육투여','Thiazide 경구투여','PTHrP 피하투여'],
 [1],'정답 ① – 경련 + 칼슘 5.1·인 상승·PTH 저하 → PTH 저하에 의한 증상성 저칼슘혈증 → calcium gluconate IV가 가장 먼저(학습지). '+_TX,[],PJ),  # 학습지 199쪽
(S,'hypoca-acute',2020,'객19','45세 여성이 얼굴의 근육경련 및 입주변 감각이상으로 응급실에 내원하여 실시한 혈액 검사이다. 치료는?\nNa+ 140mEq/dL (참고치 135-150)\nK+ 4.5mEq/dL (참고치 3.5-5.5)\nAlbumin 4.0g/d (참고치 3.5-5.3)\nCa2+ 5.8mg/dL (참고치 8.7-10.2)\nPhosphorus 4.5mg/dL (참고치 2.5-4.3)\nCr 0.9mg/dL',
 ['칼슘 및 vitamin D 투여','PTH투여','항경련제 투여','Glucocorticoid 투여','Magnesium 투여'],
 [1],'정답 ① – 낮은 칼슘·약간 높은 인 → 저칼슘혈증, 치료의 기본은 칼슘(+ 비타민 D)(학습지). '+_TX,[],PJ),  # 학습지 203쪽
(S,'hypoca-acute',2013,'객1','45세 여성이 갑상선 전절제술을 받은 뒤 손과 발이 저리고 뻣뻣함을 느꼈다. 알맞은 치료 방법은?',
 ['수액, 산소 공급','갑상선 호르몬 투여','Glucose 투여','칼슘 투여','스테로이드 투여'],
 [4],'정답 ④ – 갑상선 전절제술 뒤 부갑상선 손상(acquired hypoparathyroidism, 수술이 가장 흔함) → 저칼슘혈증 → 칼슘 투여(학습지). 강의록 p.4·11.',[],KJ),  # 학습지 211–212쪽
# ── 만성 부갑상선기능저하증 치료(hypoca-chronic) ──
(S,'hypoca-chronic',2022,'객18','1개월 전 갑상선 유두암으로 갑상선전절제술을 받은 40세 여성이 근육통으로 내원하였다. 이 환자에게 사용할 수 있는 약물 치료는?\n<lab test>\nCalcium 7.4 (참고치, 8.7-10.2)\nPhosphorus 5.6 (참고치, 2.5-4.3)\nPTH 2 (참고치, 8-51)',
 ['Calcium, Calcitonin','Calcium, Magnesium','Calcium, Loop Diuretics','Calcium, 1,25 (OH) Vitamin D','Calcium, 항경련제'],
 [2],'학습지 정답 ② – 칼슘·PTH 낮고 인 높음 → PTH absent. 학습지 해설: 인이 높으니 비타민 D(④)를 빼고 PTH 작용을 돕는 마그네슘(②). 올해 강의록 p.12·STT 3교시 28:12는 만성 부갑상선기능저하증 치료를 칼슘 + 비타민 D/calcitriol로 제시 – ansfix_hypoca.py 참고.',
 ['학습지 해설: 검사 수치 3개는 임의 복원(마그네슘 수치는 문제에 없음)'],PJ),  # 학습지 201쪽
(S,'hypoca-chronic',2018,'객20','40세 여성이 3년 전 갑상선 유두암으로 갑상선 전절제술을 받은 후 발생한 부갑상선 기능저하증으로 calcium carbonate 500mg과 calcitriol 0.25ug을 하루 두번 복용하고 있다. 검사결과가 아래와 같을 때 가장 적절한 조치는?\n혈액검사\nNa+ 138meq/dL, K+ 4.5meq/dL, 알부민 4.0g/dL, Ca 8.7 mg/dL (참고치, 8.7-10.2)\nphosphorus 4.0mg/dL (참고치, 2.5~4.3), BUN 16mg/dL, creatinine 0.9mg/dL\nPTH 3 pg/ml (참고치, 8-51), 25(OH)vitD 36ng/ml\nurinary calrium excretion 370mg/24h (참고치, 100-300)',
 ['복용중인 calcium carbonate 용량을 늘린다.','복용중인 calcitriol 용량을 증량한다.','복용중인 calcium carbonate를 calcium citrate로 변경한다.','thiazide계 이뇨제를 처방한다.','teriparatide 주사를 처방한다.'],
 [4],'정답 ④ – 혈청 칼슘은 낮은 정상인데 소변 칼슘 370 mg/24h로 고칼슘뇨 → 염분 제한 + thiazide(소변 칼슘 약 100 mg/d 감소)(학습지). 강의록 p.12.',[],PJ),  # 학습지 205쪽
(S,'hypoca-chronic',2013,'객32',_THY.replace('이었다.','이었다.',1)+' PTH = ?? 치료로 적당한 것은?',
 [],[],'정답: 칼슘과 비타민 D(학습지 ①). 학습지 복원자: 다른 선지가 기억나지 않아 ①만 복원, PTH는 낮았던 듯 – 저칼슘·고인산 → 부갑상선기능저하증 → 칼슘 + calcitriol. 강의록 p.12.',
 ['주관식으로 둠 – 학습지에 선지 ①(칼슘과 비타민 D)만 복원되고 ②–⑤는 빈칸(쪽 이미지 212–213 확인). 학습지 정답: 칼슘과 비타민 D'],KJ),  # 학습지 212–213쪽
# ── 임상 양상(hypoca-sx) ──
(S,'hypoca-sx',2023,'객10','18세 남성이 수개월 전부터 점차 심해지는 손발저림을 주소로 내원하였다. 내원하여 실시한 혈액검사상 혈중 calcium 6.0 mg/dL (참고치 8,7-10.2), albumin 4.0 mg.dl, creatininge 0.7 mg.dl, GFR 98 ml/min/1.73m2, 25(OH)Vitamin D 40 ng/ml, PTH 7 pg/ml (참고치 8-51) 이었다. 의심되는 원인질환과 가장 거리가 먼 것은?',
 ["Trousseau's sign","Chvostek's sign",'Serum phosphorus 5.0 mg/dL (참고치 2.5-4.3)','Basal ganglia calcification','Hypercalciuria'],
 [5],'정답 ⑤ – GFR·비타민 D 정상, PTH 낮음 → 부갑상선기능저하증. 고칼슘뇨는 부갑상선기능항진증 소견(단, 치료 중 비타민 D로 생길 수 있어 소변 칼슘 모니터링)(학습지). 강의록 p.8·10·11·12.',[],PJ),  # 학습지 200쪽
(S,'hypoca-sx',2022,'객16','60세 여자가 얼굴 감각이상을 주소로 병원에 내원하였다. 검사 결과 상 calcium 6.2mg/dL, albumin 4.0g/dL 등 일 때, 환자에게서 나타날 수 있는 소견들 중 가장 거리가 먼 것은?',
 ["Trousseau’s sign",'convulsion','laryngospasm','polyuria','arrythmia'],
 [4],'정답 ④ – 다뇨는 심한 고칼슘혈증(신장 농축능 저하) 소견. 저칼슘혈증은 Trousseau·경련·후두연축·QT 연장(부정맥)(학습지). 강의록 p.8.',['학습지 해설: 문제 상황은 임의 복원(2019 객21과 비슷)'],PJ),  # 학습지 200–201쪽
(S,'hypoca-sx',2019,'객21','5년 전 갑상선 유두암으로 갑상선 전 절제술을 받은 후 발생한 hypoparathyroidism으로 약물을 복용중인 65세 여성이 얼굴과 사지의 감각 이상을 주소로 왔다. 검사 결과가 아래와 같을 때 이 환자에서 나타날 수 있는 소견들 중 가장 거리가 먼 것은?\n혈액 : Na 140meq/dL (135-150), K 4.5meq/dL (3.5-5.5), albumin 4.0g/dL (3.5-5.3), calcium 6.2mg/dL (8.7-10.2), phosphorus 4mg/dL (2.5-4.3), Creatinine 0.8mg/dL, PTH 3pg/ml (8-51), 25(OH)VitD 36ng/ml',
 ['latent tetany','심전도상 qt간격의 감소','muscle spasm','intestinal cramp','convulsion'],
 [2],'정답 ② – 저칼슘혈증은 QT 연장, QT 단축은 고칼슘혈증 소견(학습지). 강의록 p.8.',[],PJ),  # 학습지 204쪽
(S,'hypoca-sx',2012,'객52',_THY+' 상기 환자에 대한 설명으로 옳지 않은 것은?',
 ['혈중 부갑상샘호르몬','EKG의 QT 간격 연장된다.','두부CT에서 뇌기저핵 석회화가 보일 수 있다.','칼슘과 비타민 D의 공급을 필요로 한다.','치료 중 24시간 소변 칼슘을 250mg 이상 유지한다.'],
 [5],'정답 ⑤ – 치료 중에는 고칼슘뇨·신석회화·결석을 막기 위해 혈청 칼슘을 낮은 정상으로 두고 소변 칼슘을 모니터링 – 250 mg 이상 유지는 틀림(학습지). 강의록 p.8·10·12.',
 ["선지 ①은 학습지에 「혈중 부갑상샘호르몬」까지만 복원(학습지 해설: PTH 7.0 pg/mL로 낮음 – 맞는 선지)"],KJ),  # 학습지 213–214쪽
(S,'hypoca-sx',2011,'객23',_THY+'\n옳지 않은 소견은?',
 ['두부 CT에서 뇌기저핵 석회화가 보일 수 있다.','칼시트리올과 칼슘을 같이 투여해야 한다.','칼슘교정시 칼슘은 높은 정상치를 치료목표로 한다.',"Chvostek's sign이 보인다.",'부감상샘호르몬이 저하되어 있다.'],
 [3],'정답 ③ – 혈청 칼슘은 낮은 정상치로 유지(고칼슘뇨·신석회화·결석 예방)(학습지). 강의록 p.12.',[],KJ),  # 학습지 214–215쪽
# ── 칼슘·인 양상(hypoca-lab) ──
(S,'hypoca-lab',2021,'객17','25세 여성이 수개월 전부터 점차 심해지는 얼굴의 감각 이상과 하지의 근육경련을 주소로 왔다. 신체검사에서 Chvostek`s 및 Trousseau`s sign을 보였다. 혈액 검사 결과는 아래와 같다. 이 환자에서 예상되는 혈액검사 결과는?\n(참고치: Calcium, 8.7-10.2; phosphorus, 2.5-4.3)\n25(OH)Vitamin D 2 ng/ml\nPTH 150 pg/ml (참고치, 8-51)',
 ['Calcium 12.5 mg/dL, phosphorus 2.0 mg/dL','Calcium 12.5 mg/dL, phosphorus 5.0 mg/dL','Calcium 9.5 mg/dL, phosphorus 2.0 mg/dL','Calcium 7.5 mg/dL, phosphorus 5.0 mg/dL','Calcium 7.5 mg/dL, phosphorus 2.0 mg/dL'],
 [5],'정답 ⑤ – 25(OH)D 낮고 PTH 높음 → 비타민 D 결핍 → 칼슘·인 모두 낮음(학습지). '+_DDX,[],PJ),  # 학습지 201–202쪽
(S,'hypoca-lab',2018,'객14','38세 여성이 수 개월 전부터 점차 심해지는 얼굴의 감각 이상과 하지의 근육경련을 주소로 내원하였다. 신체검사에서 명확한 Chvostek’s sign과 Trousseau’s sign을 보였다. 혈액검사에서 25(OH)Vitamin D 38 ng/ml, PTH 5 pg/ml (참고치, 8 - 51) 이었다. Calcium 및 phosphorus 결과 중 이 환자와 가장 관련 있는 것은?',
 ['Calcium 12.5 mg/dL (참고치, 8.7 - 10.2)\nPhosphorus 2.0 mg/dL (참고치. 2.5 - 4.3)','Calcium 12.5 mg/dL (참고치, 8.7 - 10.2)\nPhosphorus 5.0 mg/dL (참고치. 2.5 - 4.3)','Calcium 7.5 mg/dL (참고치, 8.7 - 10.2)\nPhosphorus 2.0 mg/dL (참고치. 2.5 - 4.3)','Calcium 7.5 mg/dL (참고치, 8.7 - 10.2)\nPhosphorus 5.0 mg/dL (참고치. 2.5 - 4.3)'],
 [4],'정답 ④ – 비타민 D 정상, PTH 매우 낮음 → 부갑상선기능저하증 → 칼슘↓·인↑(학습지). '+_DDX,['4지선다 – 학습지: ⑤번은 시험 시간에 오류로 지우라고 함'],PJ),  # 학습지 204–205쪽
# ── 다음 검사 25(OH)D(hypoca-25d) ──
(S,'hypoca-25d',2020,'객17','40세 여자가 일주일 전부터 손이 간헐적으로 뻣뻣해지며 입주위가 저리는 증상으로 내원하여 실시한 검사결과가 아래와 같다. 다음 검사는?\nNa+ 149meq/dL (참고치 135-150)\nK+ 4.7meq/dL (참고치 3.5-5.5)\nAlbumin 4.0g/d (참고치 3.5-5.3)\nCalcium 6.9mg/dL (참고치 8.7-10.2)\nPhosphorus 2.2mg/dL (참고치 2.5-4.3)\nCreatinine 1.1mg/dL\nPTH 160pg/ml (참고치 8.51)',
 ['혈액 calcitonin','혈액 25(OH)vitamine D','혈액 magnesium','소변 calcium excretion','소변 인산 요세관 재흡수율'],
 [2],'정답 ② – 칼슘·인 모두 낮고 PTH 높음 → 비타민 D 축 → 선별검사 25(OH)D(학습지). 강의록 p.11·16.',[],PJ),  # 학습지 202–203쪽
(S,'hypoca-25d',2017,'객33','35세 여자가 일주일 전부터 손에 간헐적으로 뻣뻣해지며 입 주위가 저리는 증상으로 내원하였다. 환자의 혈액검사결과가 다음과 같을 때 병인을 찾기 위해 가장 먼저 해야 할 검사는?\nALP 상승\nCa 6.9 (참고치, 8.7-10.2)\nP 2.2 (참고치, 2.5-4.3)\nPTH 130 (참고치 , 8-51)',
 ['혈액 calcitonin','혈액 25(OH) vitamin D','혈액 cortisol','혈액 magnesium','혈액 단백질 전기 영동 검사'],
 [2],'정답 ② – PTH가 높은데 칼슘이 낮으면 비타민 D부터 확인, 1,25(OH)₂D는 불안정해 25(OH)D를 잰다(학습지). 강의록 p.11·12·16.',[],PJ),  # 학습지 205–206쪽
(S,'hypoca-25d',2013,'객31','40세 여자가 전신 무력감과 얼굴 감각 이상을 주소로 내원하였다. 10년 전부터 크론병 기왕력을 가지고 있으며 혈액검사 소견은 다음과 같다. 감별진단을 위한 다음 검사는?\nCa 7.1 mg/dl\nP 2.1 mg/dl\n단백질/알부민 6.3/3/5 g/dl\nPTH 123 pg/dl\n신장 정상',
 ['25(OH)D','PTHrP','골밀도 검사','1,25(OH) 2 D','칼시토닌'],
 [1],'정답 ① – 칼슘·인↓, PTH↑, 크론병(흡수 장애) → 비타민 D 결핍 → 가장 특이한 선별검사 25(OH)D. 1,25(OH)₂D는 신장 문제·저항이 있을 때만(학습지). 강의록 p.11·16.',['학습지: 2012 객51과 같은 문제'],KJ),  # 학습지 212쪽
(S,'hypoca-25d',2012,'객51','40세 여자 환자가 전신허약감과 입주위 이상감각을 주소로 내원하여 시행한 혈청 전해질 검사상 칼슘 7.1 mg/dL, 인 2.1 mg/dL, 단백질/알부민 6.3/3.5 g/dL, PTH 123 pg/mL이었다. 10년 전부터 크론병의 기왕력이 있다. 신장기능이 정상일 때 다음으로 원인감별을 위해 해야 하는 검사는?',
 ['1,25(OH) 2 D','PTHrP','골밀도검사','25(OH)D','칼시토닌'],
 [4],'정답 ④ – 비타민 D 결핍의 most specific screening test는 serum 25(OH)D(1,25(OH)₂D는 not accurate reflections)(학습지). 강의록 p.16.',[],KJ),  # 학습지 213쪽
# ── 비타민 D 작용 장애 원인(hypoca-vitd) ──
(S,'hypoca-vitd',2025,'객54','Vitamin D 작용 장애의 원인들 중 1α-hydroxylation 장애가 발생하는 경우는?',
 ['간질환 (Liver disease)','Phenytoin','Rifampin','Hypoparathyroidism','Short gut syndrome'],
 [4],'정답 ④ – PTH가 1α-hydroxylation을 자극하므로 부갑상선기능저하증은 1α 장애(학습지). '+_VDT,[],PJ),  # 학습지 199쪽
(S,'hypoca-vitd',2019,'객22','체내에서 vitamin D inactive compund로 전환시키거나, vitamin D의 작용기관에 저항성을 유도하여 vitamin D 결핍을 유발하는 것은?',
 ['oncogenic osteomalacia','nephrotic syndrome','hypoparathyroidism','anticonvulsant therapy','ketoconazole'],
 [4],'정답 ④ – 항경련제(phenytoin)는 대사 증가(accelerated loss)와 target organ resistance 둘 다(학습지). '+_VDT,[],PJ),  # 학습지 204쪽
(S,'hypoca-vitd',2015,'객28','Vit D 결핍을 유발하는 것 중 기전이 다른 하나는?',
 ['Phenytoin','Ketoconazole','Renal failure','Hypoparathyroidism','Oncogenic osteomalacia'],
 [1],'정답 ① – phenytoin은 accelerated loss·target organ resistance, 나머지는 1α-hydroxylation 장애(학습지). '+_VDT,[],PJ),  # 학습지 209–210쪽
(S,'hypoca-vitd',2014,'객44','Vitamin D 결핍의 원인으로 적절하지 않은 것은?',
 ['Malabsorption','Nephrotic syndrome','Phenytoin','Liver disease','Hyperparathyroidism'],
 [5],'정답 ⑤ – 1α 장애를 일으키는 것은 부갑상선기능「저하」증, 항진증은 아님(학습지). '+_VDT,['학습지 「칼슘과 무기인 대사」 193쪽에 실림 – 올해 저칼슘혈증 수업 내용이라 여기 둠(y_ca 에서 뺀 문제)'],PJ),  # 학습지 193쪽
(S,'hypoca-vitd',2011,'객22','28세 남자가 수개월전부터 전신허약감과 입주위 이상감각을 주소로 내원하여 시행한 혈청 전해질 검사상 칼슘/인 7.1/2.1 mg/dL, 단백질/알부민 6.3/3.5 g/dL, PTH 123 pg/ml 이었다. 위 환자의 저칼슘혈증의 기전으로 가능한 것은?',
 ['유육종증 (sarcoidosis)','부갑상샘기능저하증','Thiazide 복용','갑상선기능항진증','Phenytoin 복용'],
 [5],'정답 ⑤ – 칼슘·인 모두 낮고 PTH 높음 → 비타민 D 결핍 → phenytoin(대사 증가)(학습지 복원자 풀이). '+_DDX,['학습지에 「선배님 풀이」는 ③으로 적혀 있음(PHP로 해석) – 복원자는 칼슘·인 모두 낮아 비타민 D 결핍 → ⑤로 정리, 올해 강의록 p.11·15도 ⑤ 쪽'],KJ),  # 학습지 214쪽
# ── 골연화증·비타민 D 결핍 소견(hypoca-osteomal) ──
(S,'hypoca-osteomal',2020,'객18','Osteomalacia의 원인이 아닌 것은?',
 ['Malabsorption','Phenytoin','Nephrotic syndrome','Hypophosphatemia','Hyperparathyroidism'],
 [5],'정답 ⑤ – 비타민 D 기능 장애를 일으키는 것은 부갑상선기능「저하」증(학습지). '+_VDT,[],PJ),  # 학습지 203쪽
(S,'hypoca-osteomal',2016,'객37','견갑골(scapula)의 Pseudofracture가 관찰될 때 의심할 수 있는 경우 중 가능성이 낮은 것은?',
 ['Malabsorption','Rifampin','Phenytoin','Hypothyroidism','Nephrotic syndrome'],
 [4],'정답 ④ – 견갑골 pseudofracture(Looser zone) → 골연화증 → 비타민 D 결핍 원인 중 갑상선기능저하증은 무관(학습지, 교수님 정답 공개). 강의록 p.15·19.',[],PJ),  # 학습지 207–208쪽
(S,'hypoca-osteomal',2015,'객26','Vitamin D 결핍과 관련된 내용 중 가장 거리가 먼 것은?',
 ['정상 혈액 1,25(OH)₂D3','감소된 혈액 phosphorus','상승된 혈액 Alkanline phosphatase','심전도상 short QT interval','Scapula의 pseudofracture line'],
 [4],'정답 ④ – 저칼슘혈증은 QT 연장(학습지). 강의록 p.8·16(1,25(OH)₂D often normal, ALP↑, Looser zone).',[],PJ),  # 학습지 208–209쪽
(S,'hypoca-osteomal',2014,'객45','Vit.D 결핍과 관련되지 않은 소견은?',
 ['Osteomalacia','Rickets','ALP감소',"Looser's zones",'Calvarial suture'],
 [3],'정답 ③ – 비타민 D 결핍에서 ALP는 PTH 상승에 따른 이차 변화로 「상승」(학습지). 강의록 p.16.',[],PJ),  # 학습지 211쪽
# ── 비타민 D 대사(hypoca-store) ──
(S,'hypoca-store',2014,'객43','Vitamin D의 대사과정 산물 중 major circulating and storage form은 무엇인가?',
 ['7-dehydrocholesterol','Cholecalciferol','Dehydrocholescalciferol','25-hydroxy vitamin D','1, 25-hydroxy vitamin D'],
 [4],'정답 ④ – 간의 25-hydroxylation 산물 25(OH)D가 major circulating and storage form(학습지). 강의록 p.12(분홍 half life 2–3 wks).',[],'박지현(김지혜)'),  # 학습지 211쪽
# ── PTH 저항(hypoca-php) ──
(S,'hypoca-php',2021,'객18','단신(short stature)으로 내원한 18세 여자의 plain hand X-ray 사진이다. 의심되는 원인질환에서 동반될 수 있는 검사소견과 가장 거리가 먼 것은?',
 ['Calcium 7.1mg/dL (참고치, 8.7-10.2)','phosphorus 5.0mg/dL (참고치, 2.5-4.3)','PTH 205 pg/ml (참고치, 8-51)','PTH 45 pg/ml (참고치, 8-51)','PTH 4 pg/ml (참고치, 8-51)'],
 [5],'정답 ⑤ – 단신·4번째 중수골 단축 → AHO → PHP(PTH 저항이라 PTH 높음) 또는 PPHP(PTH 정상). PTH가 낮은 것은 부갑상선기능저하증(학습지). 강의록 p.6–7.',
 ['그림 문항 – 손 X선(학습지 202쪽)'],PJ),  # 학습지 202쪽
(S,'hypoca-php',2017,'객35','단신(short stature)을 보이는 23세 여자의 혈액 소견 및 손의 단순 X-ray 사진이다. 가장 가까운 진단명은?\nNa+ 140 meq/dL, K+ 4.7 meq/dL,\nBun 18 mg/dL, Cr 1.0 mg/dL,\nCa 7.1 mg/dL (참고치 8.7-10.2),\nP 5.0 mg/dL (참고치 2.5-4.3),\n부갑상샘호르몬 205 pg/ml (참고치 8-51)',
 ['Pseudohypoparathyroidism','Pseudopseudohypoparathyroidism','Acquired hypoparathyroidism','Osteitis fibrosis cystica','Osteomalacia'],
 [1],'정답 ① – 저칼슘·고인산 + PTH 상승 + 4·5번째 중수골 단축(AHO) → PHP(학습지). 강의록 p.5–7.',
 ['그림 문항 – 검사 결과와 손 X선(학습지 206쪽)'],PJ),  # 학습지 206쪽
(S,'hypoca-php',2015,'객27',"혈액 내 Ca2+ 수치와 PTH 수치가 정상이며 Abright's heredity osteodystropy(AHO) 소견을 동반하는 질환은?",
 ['Pseudohypoparathyroidism Ia','Pseudohypoparathyroidism Ib','Pseudohypoparathyroidism II','Pseudopseudohypoparathyroidism','Acrodysostosis'],
 [4],'정답 ④ – PPHP: 칼슘·PTH 정상 + AHO(학습지). 강의록 p.6 TABLE 422-6.',[],PJ),  # 학습지 209쪽
(S,'hypoca-php',2014,'객40','아래 소견을 나타내는 가장 적합한 질환은?\nSerum calcium 9.5 (8.5~10.2 mg/dL)\nSerum phosphorus 3.8 (2.4~4.1 mg/dL)\niPTH 40 (10~55 pg/mL)\nX-ray 4th, 5th metacarpal shortening\nRound face',
 ['PHP-Ia','PHP-Ib','PHP-II','(학습지에 ④ 선지 복원 안 됨)','PPHP'],
 [5],'정답 ⑤ – 칼슘·인·PTH 정상 + 중수골 단축·둥근 얼굴(AHO) → PPHP(학습지). 강의록 p.6 TABLE 422-6.',['학습지 원문에 ④ 선지가 비어 있음(쪽 이미지 210 확인)'],'김지혜(강의 박지현)'),  # 학습지 210쪽
# ── CKD(hypoca-ckd) ──
(S,'hypoca-ckd',2017,'객34','25년전 당뇨와 고혈압을 진단받고 치료중인 55세 남자 환자의 혈액검사 소견이다. 동반되는 검사실 소견 중 가장 먼 것을 하나 고르시오.\n현재 creatinine 4,2mg/dL [참고치 0.8-1.5]\n내원 1년전 creatine 2.9mg/dL',
 ['Hypocalcemia','Hyperphosphatemia','1,25(OH)2Vitamin D 감소','PTH 증가','FGF23 감소'],
 [5],'정답 ⑤ – CKD에서는 인 배설이 줄어 FGF23이 「증가」하고 1,25(OH)₂D 생성↓·PTH↑·저칼슘·고인산(학습지, 문제풀이 시간 교수님 풀이). 강의록 p.5·15.',[],PJ),  # 학습지 206쪽
(S,'hypoca-ckd',2015,'객23','55세 남자가 20년 전부터 당뇨병과 고혈압으로 치료중이다. 혈액 검사결과가 아래와 같을 때 예상되는 소견이 아닌 것은?\nCreatinine 3.5 mg/dL (참고치 0.8-1.5)\n｢1년 전 검사 3.2｣',
 ['PTH 상승','Hypocalcemia','Hyperphosphatemia','FGF23감소','1,25(OH) Vit D 감소'],
 [4],'정답 ④ – CKD는 FGF23↑로 1,25(OH)₂D 생성이 떨어짐(principal)(학습지). 강의록 p.5.',[],PJ),  # 학습지 208쪽
(S,'hypoca-ckd',2016,'객35','Chronic kidney disease를 동반한 55세 남자에서 일반적으로 필요한 칼슘 대사관련 사항 중 옳지 않은 것은?',
 ['Active vitamin D의 투여','Aluminum-containing phosphate antiacid를 피한다.','혈중 PTH치를 10-30 pg/ml (참고치, 8-51)으로 유지','하루 1-2g의 칼슘 섭취','인 (phosphate) 제한 식이'],
 [3],'정답 ③ – CKD에서는 PTH를 100–300 pg/mL로 유지(학습지). 강의록 p.5(인 제한, 칼슘 1–2 g/d, calcitriol 0.25–1 μg/d).',['학습지: ②(알루미늄 제산제 회피)는 강의록에서 찾을 수 없었음'],PJ),  # 학습지 207쪽
# ── 원인 분류(hypoca-cause) ──
(S,'hypoca-cause',2016,'객33','저칼슘혈증(Hypocalcemia)의 원인 중 부갑상선 호르몬 (PTH) 분비 감소와 관련될 수 있는 경우는?',
 ['Anticonvulsant therapy','Intestinal malabsorption','Vitamin D-dependent rickets','Pseudohypoparathyroidism','Severe hypomagnesemia'],
 [5],'정답 ⑤ – PTH absent = 유전성·후천성 부갑상선기능저하증, severe hypomagnesemia. 나머지는 PTH ineffective(학습지). 강의록 p.4–5.',[],PJ),  # 학습지 206–207쪽
# ── 부갑상선기능항진증 비수술 추적(hypoca-mon) – 학습지 「골다공증」 단원에 실린 문제 ──
(S,'hypoca-mon',2018,'객17','65세 여성이 건강검진에서 혈중 total calcium 이 상승된 소견(11.0mg/dL [참고치 8.7~10.2]) 이 보여 추가로 실시한 검사 결과는 아래와 같다. 호소하는 증상은 없었으며 과거력 및 가족력상 특이소견은 없었다. 다음 단계 검사는?\nNa+ 138meq/dL, K+ 4.5 meq/dL, 알부민 4.0 g/dL, phosphorus 2.0 mg/dL (참고치 2.5~4.3), BUN 16mg/dL, Cr 0.9 mg/dL PTH 98 pg/ml (참고치 8~51) 25(OH)VitD 32ng/ml Urinary calcium excretion 180mg/ 24h(참고치 100~300)',
 ['serum osteocalcin','serum cross-linked C-telopeptide','Thyroid function test','DXA of the one-third distal radius','Renal ultrasonography'],
 [4],'정답 ④ – 칼슘↑·인↓·PTH↑, 25(OH)D 정상 → 무증상 일차성 부갑상선기능항진증 → 수술 적응증 판단에 DXA(요추·고관절·원위 1/3 요골 세 부위). 강의록 23번 p.1(=19번 p.14) TABLE 422-3: DXA every 1–2 yrs(3 sites), abdominal imaging은 if indicated.',
 ['학습지 「골다공증」 240–241쪽에 실림 – 내용은 부갑상선기능항진증(23번 p.1)이라 여기 둠','학습지 해설: 골다공증을 의심해 DXA로 골밀도를 확인한다고 풀이'],PJ),  # 학습지 240–241쪽
]
