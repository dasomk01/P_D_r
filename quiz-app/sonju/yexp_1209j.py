# 🎓 올해 수업 기준 재점검 – y_1209 'preop2'(정연준 출제분 60장). yexp_1209.py 의 「정연준 12/9 강의 자료 아직 없음」 CLS 를 덮어씀(파일 이름순 뒤).
# 근거: 12/9 5–6교시 정연준 강의록 「Principles of Preoperative Preparation」 51쪽(필기 포함 페이지 이미지 확인) + STT 5교시·6교시 전부.
# 결과: 정답 바꿈 없음 · 2010 객54(postop-risk)만 채점 제외(ansfix_1209j) · 문제 글 보완 2(stemfix_1209j) · 범위 외/읽기 카드(audit/mv/rv_1209j.json)
_J='🔎 정연준 12/9 강의록 「Principles of Preoperative Preparation」 '
def _S(t,h=5): return 'STT 12/9 %d교시 정연준 약 %s' % (h,t)
_O='🔎 올해 정연준 강의록(51쪽, 수술 「전」 준비만)·STT에 수술 후 합병증 내용 없음. '
CLS = {
 'preop-cirrpe': _J+'p.19 「TY 간기능 장애 – 병력·신체 진찰」(황달·spider angioma·palmar erythema·caput medusae·복수·asterixis·곤봉지 등, p.20–23 사진), skin turgor 감소는 p.18 체액 결핍 소견(증가는 어디에도 없음) · '+_S('22:08–23:03')+' 「이게 시험에 나온다고」「신체 진찰은 내가 분명히 중요하다고」. → ⑤ 그대로.',
 'preop-screen': _J+'p.7–8 선별검사 표(Hb·Cr·혈당·LFT·응고·hCG·ECG·흉부 X선 – 적응증별) · '+_S('06:17')+'. creatinine은 신기능 평가(p.8·17). → ④ 그대로.',
 'preop-med': _J+'p.49 「TY 수술 당일 복용할 약 / 중단할 약」: 당일 아침 = 심장약·항고혈압제(CCB·β-blocker)·호흡기약·항경련제·정신과약 / aspirin·clopidogrel 7–10일 전 중단, metformin 당일 중단(p.28) · '+_S('07:32',6)+' 「시험에 나올 건데 어떤 약을 며칠 끊어야 될 것인지」, '+_S('23:38–24:39',6)+'. 2018 객19 ⑤ 「조영제 회피」는 p.18 「이차적 신손상 예방」(필기·STT 5교시 약 16:26 조영제)으로도 맞음. → 학습지 정답 그대로.',
 'preop-cp': _J+'p.24 Child–Pugh 표 – encephalopathy·ascites·total bilirubin·albumin·PT(INR), 필기 「5」 · '+_S('25:52')+' 「표 다 외울 필요 없고 5가지 항목 알아야」. direct bilirubin·aPTT는 항목 아님. → 학습지 정답 그대로.',
 'preop-defer': _J+'p.13 MI 후 4–6주·CHF 12개월 / p.25 급성간염 → 선택 수술 연기, Child C 수술 피함 / p.37 급성 VTE 후 가능하면 1개월 이상 연기 / p.30 갑상선 – 증상 있는 기능 이상만 교정 후 수술(필기 「교정후」), 경한 기능저하증은 연기 불필요 · '+_S('32:26')+'. → ① 그대로.',
 'preop-stop': _J+'p.49 당일 복용(항고혈압제·항부정맥제·항경련제·정신과약) / 중단(항혈소판제 7–10일, warfarin 4–5일, estrogen 등) · '+_S('23:38–24:39',6)+'. → 학습지 정답 그대로.',
 'preop-goldman': _J+'p.11 Goldman 표(필기 동그라미) – S3 gallop·JVD 11점 > 6개월 내 MI 10점 > 비동성 리듬 7점 = PVC >5회 7점 > 70세 초과 5점 … / Class IV(≥26점) 사망 등 78%, p.13 MI 후 4–6주·CHF 12개월 · '+_S('08:40–10:13')+' 「낼라다가 안 냈어요. 알고 계시면 되고」. 2017 객2는 p.11 점수로도 ② MI 10점이 최고(보기에 S3 없음) – 학습지 정답 상자 ③은 오기, 해설대로 ②.',
 'preop-dayof': _J+'p.49 「TY 당일 복용」: β-blocker(propranolol·atenolol) 등 심장약 당일 아침 복용 / clopidogrel·aspirin 7–10일, NSAID, warfarin, estrogen 중단 / p.28 metformin·sulfonylurea 당일 중단 · '+_S('23:38',6)+'. → 학습지 정답 그대로.',
 'preop-dm': _J+'p.27–29 「당뇨 TY(종합)」: 장시간형 인슐린·sulfonylurea·metformin 중단(metformin – lactic acidosis) → 단시간·중간형 인슐린, 수술 중·후 혈당 80–150 mg/dL(p.29) · '+_S('29:28')+' 「당뇨도 내가 한 문제를 낼 텐데 … 종합해서」. → 학습지 정답 그대로.',
 'preop-warf': _J+'p.37 「TY 어떤 약을 얼마나 끊나」: warfarin 수술 4–5일 전 중단, INR(PT) 1.5 이하 확인, 응급이면 vitamin K·FFP로 교정 · '+_S('07:32–08:21',6)+'. → ③ PT 그대로.',
 'preop-abx': _J+'p.47 예방적 항생제 – 피부 절개 전 60분 이내 첫 투여, 긴 수술은 반감기 2배 간격 재투여 · '+_S('22:03–22:53',6)+'. 학습지 「절개 30분 전」도 60분 이내라 맞음. → ③ 그대로.',
 'preop-abxind': _J+'p.48 창상 분류 – Clean(예: 서혜부 탈장·갑상선·유방): 예방적 항생제 원칙적 불필요, 단 인공물(mesh) 삽입·고위험은 사용 / Clean-contaminated(위·대장 절제)·Contaminated·Dirty(천공, 필기 「예방X → 치료」) · '+_S('22:53',6)+'. ⚠️ 요즘 서혜부 탈장은 mesh를 넣는 경우가 많아 예외가 될 수 있음 – 학습지 정답 ② 그대로.',
 'preop-liver': _J+'p.25 간질환 접근: 급성간염 – 선택 수술 연기 / 만성간염 – 대부분 안전 / 간경화 – Child–Pugh로 위험 평가 / p.26 간경화에서 수술 전 평가가 흔한 질환 = 탈장·담낭염(필기 「2m/c」), 배꼽 탈장이 서혜부 탈장보다 재발 위험 큼 · '+_S('25:52–27:36')+'. 2012 객19 「옳지 것은」은 ①②④⑤가 틀리고 ③만 맞아 「옳은 것은」으로 보완(stemfix_1209j).',
 'preop-aspirin': _J+'p.49 aspirin 수술 7–10일 전 중단(혈소판 수명) · '+_S('23:38–24:39',6)+'. → ③ 그대로.',
 'preop-smoke': _J+'p.16 「TY 폐합병증 예방」 – 금연 수술 2개월 전부터, 호흡 운동·incentive spirometry, 기관지 확장제, 감염 치료, epidural 진통 등 · '+_S('13:25')+' 「이것을 내가 시험해낼 테니까 … 주관식 문제 … 예방하는 방법」, '+_S('27:48',6)+' 요약. 선배 야첵 TY(2023)도 「호흡기 예방 – 금연」. → 2개월 그대로.',
 'preop-tpn': _J+'p.43 영양: 심한 영양불량 → 수술 전 7–10일 TPN이면 합병증 30–40%↓(필기 「→X!」) · '+_S('18:49–19:42',6)+' 「(일상적 술전 TPN은) 할 필요 없다 결론」. → 7–10일 그대로(심한 영양불량에 한함).',
 'postop-ileus': _O+'올해 양재도 12/9 「외과 수술후 관리」 p.3 장마비·p.7 통증 → 장운동↓·ileus, 정연준 p.16 epidural 진통(폐합병증 예방). → ⑤ 그대로.',
 'postop-woundssi': _O+'올해 양재도 12/9 p.10 「3–7일 – 감염(상처감염 등)」과 맞음. → ④ 그대로.',
 'postop-woundser': _O+'장액종(seroma)·열개·혈종 구분은 올해 어느 강의록·STT에도 없음 → 🚫 범위 외(audit/mv/rv_1209j.json). 학습지 정답 ③ 그대로.',
 'postop-bowel': _O+'장 부위별 운동 회복 시간(소장 즉시·위 24–48·대장 48–72시간)은 올해 자료에 없음 → 🚫 범위 외. 학습지 정답 ⑤ 그대로.',
 'postop-hypo': _O+'저체온 자체는 올해 다른 수업(마취·환경 손상)에서 떨림·응고 저하 정도만 – 「감염 증가」 선지 근거는 올해 자료에 없음 → 📖 읽기 카드. 학습지 정답 ③ 그대로.',
 'postop-stress': _O+'올해 양재도 p.8 「Effect of pain – Endocrine」에 catecholamine·cortisol·glucagon 증가만, renin·aldosterone·thyroxine 언급 없음 → 정답 근거를 올해 자료로 확인 못 함(⚠️ 일반적으로 renin–aldosterone도 증가, thyroxine이 더 그럴듯) → 📖 읽기 카드, 학습지 정답 ③ 그대로(확인 필요).',
 'postop-risk': _O+'정연준 p.31 「스테로이드 복용 → HPA axis 억제 → 설명 안 되는 저혈압」 – 부신피질 기능 부족은 오히려 위험 인자, 고령(p.42)·비만(p.44)·스테로이드(p.31)도 위험 인자, DKA는 올해 자료에 없음 → 학습지 「①?」를 올해 자료로 지지할 수 없어 ⚖️ 채점 제외(ansfix_1209j).',
}
