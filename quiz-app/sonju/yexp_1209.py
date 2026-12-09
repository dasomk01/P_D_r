# 🎓 올해 수업 기준 점검 – y_1209(학습지 405–466 새 문항). 묶음별(CLS).
# 근거: 12/9 1–3교시 양재도 강의록 「마지막TY. 외과 수술후 관리」(22쪽) · 「영양 평가 및 지원_V1」(74쪽, p.72–73 이미지 확인) · STT 「1209 양재도.txt」 00:01–44:57 전부(nextStart 없을 때까지).
#   12/9 5–6교시 정연준 「수술 전 환자 관리 1·2」: Somed에 강의록·STT 없음(12/9 두 번 확인) → 정연준 묶음은 학습지 기준.
# 결과: 정답 수정(ansfix) 없음 – 올해 자료와 어긋나는 학습지 정답 없음.
_P='🔎 12/9 양재도 강의록 「외과 수술후 관리」 '
_N='🔎 12/9 양재도 강의록 「영양 평가 및 지원」 '
_J='🔎 정연준 12/9 강의 자료 아직 없음 → 학습지 기준. '
def _S(t): return 'STT 12/9 양재도 약 '+t
CLS = {
 # ── 양재도 (영양) ──
 'nutr-dx': _N+'p.29 「선별 도구」 표에 MUST·NRS 2002·MNA-SF·PNI(Prognostic Nutritional Index)·MST·PINI 등이 있으나 INS(간이영양지수)·「진단과 예후 평가」 구분은 없음(정연준 옛 「영양수액」 강의록 내용). → 학습지 정답 ④ 그대로(올해 강의록으로 판정 불가).',
 'nutr-ratio': _N+'에는 비단백 칼로리 : 질소 비율(간부전 200:1·신부전 300–400:1·패혈증 80–100:1)이 없음 – p.72 「총열량은 탄수화물·지질·아미노산의 열량을 합산」, 「영양상태·장기기능·체액상태·대사적 내성에 따라 개별 처방」, p.65 「심부전·신부전 등 장기부전은 절대 금기 아님, PN 조성 조절」뿐. → 정연준 옛 강의록 기준 학습지 정답 그대로.',
 'nutr-scr': _N+'p.29 선별 도구(MUST·NRS 2002·MNA-SF …), p.30 NRS 2002 Step 1, p.34·38–39 TSF·MAC·MAMC는 신체계측(anthropometry), p.41 CHI는 검사실 지표. → ⑤ NRS 그대로.',
 'nutr-excess': _N+'p.18 「영양과잉의 영향」: 고혈압·심혈관질환·뇌혈관질환·제2형 당뇨병·대사증후군·골관절염·암(「過猶不及」). → ② 그대로.',
 'nutr-tpn': _N+'p.73 「정맥영양 문제점」: Fluid overload, Hyper/hypoglycemia, Electrolyte imbalance(필기 분홍 상자 「m/c」 – hyperglycemia와 함께), liver/gallbladder dysfunction·fatty liver, allergic reaction, central line infection, refeeding syndrome / p.60–61 경장영양 문제점: 운동 장애·변비·설사, dehydration. '+_S('42:30')+' 「가장 많은 것이 … 당 문제가 가장 큰 문제고 그다음에 의외로 일렉트로가 깨진다」, 43:28 「경장 영양과 정맥 영양의 합병증에 대해서 나올 수가 있겠죠」. → ③ 그대로.',
 'nutr-scrreq': _N+'p.26 「Nutritional Screening – Should be a simple & rapid process, sensitive enough to detect all nutritional risk pts., Four basic questions」, p.24 영양검색 = 빠르고 쉽게·짧은 시간·저비용. → ② 그대로.',
 # ── 양재도 (수술 후 관리) ──
 'postop-eras': _P+'p.14·17 ERAS Postoperative: Early removal of drains and tubes, Stop IV fluids, Multimodal opioid sparing pain control, Early mobilization, Early oral intake. p.11 main concepts(수술 스트레스↓, 생리 기능 유지, 조기 보행). '+_S('12:21')+' 「이라스의 개념 정도는 좀 알고 있어라」. → ⑤ 그대로.',
 'postop-fever': _P+'p.9 「수술(전신마취 후) 초기 가장 많은 발열 원인: 무기폐」, p.10 첫 48시간 이내 – 무기폐(가장 많음)·수혈 후·이미 존재한 감염 / 3–7일 – 감염(요로기계·상처감염·폐렴·문합부 누출) / 7일 이후 – 감염·농양·DVT/PE. '+_S('07:00')+' 「하루 이틀 동안에 열이 가장 많이 나는 것이 무기폐 … 빨간색 … 시험으로 나온다」, 12:21 「초기에 가장 발견되는 것 중의 하나가 바로 무기폐」. → 무기폐 그대로(2023 ①·2022 ④·2021 ①).',
 'postop-feverdef': _P+'p.9 「수술 후 발열 – 수술 후 합병증의 중요 sign, 감별질환: 수술적·마취적·약물·수혈의 원인·감염, 시기에 따른 관리 필요」. '+_S('06:04–07:00')+' 「수술이 열나는 것은 당연하면서도 되게 중요한 사인 … 약물·수혈로 생기는 경우도」. → ① 그대로.',
 'postop-exam': '🔎 올해 양재도 강의는 「수술 후 관리」만(강의록 22쪽에 수술 전 진찰 ROS 없음) – '+_S('13:13')+' 「수술 전 관리는 정연준 교수님께서 하셨죠」. 2021 「외과 수술 전후 관리」 강의록 기준 학습지 정답 ③ 그대로.',
 'postop-dvt': '🔎 올해 양재도 강의록에 수술 전 예방조치(당뇨·호흡기·DVT prophylaxis·장청소·예방적 항생제) 슬라이드 없음 – 수술 전 관리는 정연준 수업('+_S('13:13')+'). p.10 「7일 이후 DVT/PE」만. 학습지 정답 ⑤ compression stocking 그대로.',
 # ── 정연준 ──
 'preop-cirrpe': _J+'(2025 학습지: 수업에서 간경화 신체 소견을 사진과 함께 강조) → ⑤ 그대로.',
 'preop-screen': _J+'(2025 학습지: 강의 마지막에 검사별 목적 강조) → ④ 그대로.',
 'preop-med': _J+'수술 당일 아침 복용 = 심장약·항고혈압제(CCB)·호흡기약·항경련제·정신과약 / 중지 = aspirin·clopidogrel 7–10일, metformin, NSAIDs, estrogen 4주. 올해 양재도 수업엔 없음.',
 'preop-dayof': _J+'β-blocker(propranolol·atenolol)는 당일 아침 복용. 올해 양재도 수업엔 없음.',
 'preop-stop': _J+'항혈소판제는 수술 전 중단, 항부정맥제는 당일 복용. 올해 양재도 수업엔 없음.',
 'preop-aspirin': _J+'aspirin 7(–10)일 전 중지. 올해 양재도 수업엔 없음.',
 'preop-cp': _J+'Child–Pugh = encephalopathy·ascites·total bilirubin·albumin·PT/INR(direct bilirubin·aPTT 아님). 학습지 「킹야」. 올해 양재도 수업엔 없음(12/8 윤재철·12/1 유희철 수업도 Child–Pugh 항목은 안 다룸 – 앱 검색 기준).',
 'preop-defer': _J+'(2022 교수님 해설강의로 답 공개) → ① 그대로.',
 'preop-goldman': _J+'S3 gallop/JVD 11점 > MI <6개월 10점. 매년 출제(학습지 「킹킹킹야」). 2017 객2는 학습지 정답 상자 ③이 해설 결론(②)과 달라 해설대로 ②.',
 'preop-dm': _J+'long-acting insulin·sulfonylurea·metformin 중지 → short/intermediate insulin, 목표 혈당 80–150 mg/dL.',
 'preop-warf': _J+'warfarin → INR(PT) 확인·1.5 이하로 reverse.',
 'preop-abx': _J+'예방적 항생제 첫 투여 = 절개 30분 전(안). (강상율 11/26 수업 「수술부위 감염 및 예방」도 같은 주제 – 앱 y_wound 「절개 1시간 전 이내」 문항과 비교 주의)',
 'preop-abxind': _J+'clean wound(서혜부 탈장 교정)는 예방적 항생제 필요 없음.',
 'preop-liver': _J+'급성간염 선택 수술 연기, 만성간염 대부분 안전, 간경화 Child–Pugh, 흔한 수술 전 평가 질환 = 탈장·담낭염, 서혜부 탈장이 배꼽 탈장보다 재발 위험 적음.',
 'preop-smoke': _J+'금연은 수술 2개월 전부터(무기폐·폐렴 예방엔 최소 4일). 올해 양재도 ERAS p.14 Preadmission 「Cessation of smoking」(기간 없음), p.18 ERAS 논문 표 「At least 4 weeks of preoperative smoking cessation」(작은 글씨, 강조 없음) – 학습지 답 2개월 그대로.',
 'preop-tpn': _J+'수술 전 7–10일 TPN(심한 영양불량) → 합병증 30–40%↓. 올해 양재도 영양 강의록엔 수술 전 TPN 기간 없음(p.52 경장영양 시작 시기 「경구섭취 불가 7~14일 이상 예상」은 다른 내용).',
 'postop-ileus': _J+'epidural analgesia는 ileus 예방. 올해 양재도 p.3 수술 합병증 「장마비」·p.7 통증이 motility↓·ileus 유발만 – 학습지 정답 ⑤ 그대로.',
 'postop-woundssi': _J+'POD 5–6 발적·열감·종창·통증 = 창상감염. 올해 양재도 p.10 「3–7일 이내 – 감염(요로기계, 상처감염 …)」과도 맞음. → ④ 그대로(2010 주26은 학습지 정답 칸이 비어 풀이로 ④).',
 'postop-woundser': _J+'술 후 1–2주, 발적·열감 없음, 출렁거림 = 장액종. → ③ 그대로.',
 'postop-bowel': _J+'소장 즉시 → 위 24–48시간 → 대장 48–72시간. → ⑤ 그대로.',
 'postop-hypo': _J+'저체온 → poor wound healing·감염 증가, 출혈 위험 증가, 혈관 수축. → ③ 그대로.',
 'postop-stress': _J+'⚠️ 학습지 정답 ③ renin은 근거 없음(복원자도 풀이 못 찾음) – 수술 스트레스엔 renin도 증가가 일반적, thyroxine은 보통 늘지 않음. 올해 양재도 p.8 「Effect of pain – Endocrine: catecholamine·cortisol·glucagon 분비↑」엔 renin·thyroxine 언급 없음 → 정답 변경 근거가 올해 자료엔 없어 그대로 둠(확인 필요).',
 'postop-risk': _J+'학습지 정답 「①?」(복원자 불확실) 그대로.',
}
