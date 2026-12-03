# 🔥 출제경향 예상문제 – 김연동(q25_anes, 12/3 5교시 흡입마취제·국소마취제).
# 근거: 「시험에 낸다」는 직접 발언은 STT에 없음. 대신 ① 약 33:19 「우리가 공부를 할 때는 최소한 우리가 쓰는 약의 … 분배 가스 계수라든지 MAC 값이 알려져 있습니다」
#      ② 약 55:49–57:16 마무리 요약(강의록 p.70 Summary와 같은 순서: balanced anesthesia·MAC·B/G·MH·Na 채널·Ester/Amide·차등차단·LAST·PDPH)
#      ③ 강의록 ★ 표시 쪽: p.38 MAC, p.47 Malignant hyperthermia, p.64–65 Differential blockade, p.66 LA + vasoconstrictor, p.67 Side effects, p.69 PDPH
#      ④ 학습지 2025(김연동) – 흡입마취제 기본 특징(MAC·B/G·sevo)·국소마취제 기전(Na 채널) 2문제, 「강조하신 부분은 아닌데 시험으로 나왔습니다 … 수업 전체 리뷰 필요」.
# 사실·수치는 강의록·STT(q25_anes 해설)에 있는 것만. q25 티야와 다른 각도로.
def H(q, t, p): return '🔥출제경향 김연동 – 「' + q + '」(STT 12/3 약 ' + t + ') · 강의록 p.' + p
_SUM = '마무리 요약 「프리마취제와 국소마취제가 … 의식 소실 … 1 MAC … 말리그넌트 하이퍼서미아 … 차단되는 순서가 신경의 크기에 따라」'
TQ = {'q25_anes': [
('흡입마취제','cg-an-01','흡입마취제 A는 1 MAC 1.17%·혈액/가스 분배계수 1.46, B는 1 MAC 6.6%·분배계수 0.42이다(강의록 표 4-1). 옳은 비교는?',
 ['A가 역가가 더 높고, B가 유도·각성이 더 빠르다','A가 역가가 더 낮고, 유도·각성도 더 느리다','B가 역가가 더 높고, 유도·각성도 더 빠르다','B가 역가가 더 높고, 유도·각성은 더 느리다','두 약의 역가와 유도 속도는 같다'],1,
 '⭐ 강의록 p.39·70 「MAC↓ = 강한 약」(Higher MAC → Lower potency), p.40–41·70 「Blood/Gas 계수↓ → 빠른 유도·각성」. A = Isoflurane(1.17, 1.46), B = Desflurane(6.6, 0.42) – 표 4-1. STT 약 33:19 「최소한 … 분배 가스 계수라든지 MAC 값」. 2025 기출(객1)도 MAC·혈액 용해도를 같이 물음.',
 ['정답.','A(iso)는 MAC이 낮아 역가가 더 높음.','B(des)는 MAC 6.6으로 역가가 낮음.','B는 역가가 낮고 더 빠름.','둘 다 다름.'],
 H('최소한 우리가 쓰는 약의 … 분배 가스 계수라든지 MAC 값이 알려져 있습니다','33:19','39·42·70')),
('악성고열','cg-an-02','60 kg 여자가 desflurane·succinylcholine으로 마취 중 ETCO2가 설명 없이 오르고 빈맥·교근 강직이 생겼다. 강의록 요약에 따른 원인 유전자와 dantrolene 첫 용량은?',
 ['RYR1 변이 – 150 mg IV','RYR1 변이 – 15 mg IV','CFTR 변이 – 150 mg IV','Pseudocholinesterase 결핍 – 150 mg IV','RYR1 변이 – 600 mg IV'],1,
 '⭐ 강의록 p.47(★): 유전성 골격근 질환(RYR1 변이, 상염색체 우성), triggering = inhaled anesthetics + succinylcholine, 설명되지 않는 ETCO2↑(가장 이른 징후), Dantrolene 2.5 mg/kg IV(반복 가능) → 2.5 × 60 = 150 mg. p.70 Summary 「inhaled anesthetics + succinylcholine → ETCO2↑ → Dantrolene」.',
 ['정답.','1/10 용량.','낭포성 섬유증 유전자.','succinylcholine 작용 연장의 원인(강의록 p.58 Ester 주의 환자) – MH 아님.','10 mg/kg로 계산.'],
 H(_SUM,'56:37','47·70')),
('차등 차단','cg-an-03','척추마취 후 시간이 지나며 차단되는 순서(강의록 ★)로 옳은 것은?',
 ['자율신경 → 통각·온도 → 촉각·압각 → 운동','운동 → 촉각·압각 → 통각·온도 → 자율신경','통각·온도 → 자율신경 → 운동 → 촉각·압각','촉각·압각 → 통각·온도 → 자율신경 → 운동','자율신경 → 운동 → 통각·온도 → 촉각·압각'],1,
 '⭐ 강의록 p.65(★) As time passes(차단되는 순서): Autonomic → Pain, Temp → Touch, Pressure → Motor. 운동신경은 가장 늦게 차단되고 회복은 역순. p.70 Summary 「Differential blockade: B > C ≈ Aδ > Aγ > Aβ > Aα(교감 → 통증 → 운동)」. 2017 기출 객20(교감 – 통각·온각 – 근육긴장 – 운동·위치감각).',
 ['정답.','완전히 거꾸로.','자율신경이 가장 먼저.','자율신경이 가장 먼저.','운동은 가장 늦게.'],
 H('신경의 크기에 따라 … 차단되는 순서','49:42–50:32·57:16','64·65·70')),
('LAST','cg-an-04','강의록 요약의 「LAST: CNS → CV toxicity → 20% lipid emulsion」에 맞는 설명은?',
 ['보통 입 주위 저림·이명·금속맛이 먼저, 이어 경련·부정맥·심정지로 진행한다','심정지가 먼저 오고 회복 뒤에 CNS 증상이 나타난다','Lipid emulsion은 심정지가 확인된 뒤에만 준다','≤ 70 kg 환자의 bolus는 체중과 관계없이 100 mL이다','CPR 중 epinephrine은 고용량(≥ 10 μg/kg)으로 준다'],1,
 '⭐ 강의록 p.68: 의심 – 주사 직후 입 주위 저림·이명·금속맛 → 경련·의식저하 → 부정맥·심정지 / 즉시 주입 중단·도움 요청·lipid emulsion 가져오기 / ≤ 70 kg: 1.5 mL/kg bolus → 0.25 mL/kg/min, > 70 kg: 100 mL bolus → 200–250 mL를 15–20분간 / 심정지 시 epinephrine 소량(≤ 1 μg/kg). p.70 Summary. STT 약 53:52 「초기에 바로 투여를 해야」.',
 ['정답.','순서가 반대.','초기에 바로.','100 mL는 > 70 kg.','소량(≤ 1 μg/kg).'],
 H('리피드 이멀전 … 초기에 바로 투여를 해야 되는데','53:52','67·68·70')),
('PDPH','cg-an-05','PDPH(경막천자후두통) 위험을 높이는 조합으로 강의록(★)과 맞는 것은?',
 ['젊은 임신부 + 굵은 cutting needle','고령 남성 + 가는 pencil-point needle','고령 여성 + Whitacre needle','젊은 남성 + Sprotte needle','소아 + 가는 pencil-point needle'],1,
 '⭐ 강의록 p.69(★): Risk – 젊은 연령, 여성, 임신, 굵은 바늘·cutting needle(빨강); pencil-point needle(Whitacre, Sprotte) 사용 시 위험↓. p.70 Summary 「PDPH: 체위성 두통 → Epidural blood patch」. 학습지 PDPH 문제는 2011–2021 매년 출제(「질문은 같고 선지만 달라지는 문제」).',
 ['정답.','위험이 낮은 조합.','pencil-point – 위험↓.','pencil-point – 위험↓.','pencil-point – 위험↓.'],
 H('척추마취하고 나서 또 이런 것도 되게 많이 생겨요','54:57–55:49','69·70')),
('국소마취제 + epinephrine','cg-an-06','Lidocaine에 epinephrine을 섞을 때 강의록 ★ 슬라이드의 이점과, 최대 권장량 표에서 달라지는 값의 연결로 옳은 것은?',
 ['전신 흡수·독성↓, 작용시간↑ – 최대량 4.5 → 7 mg/kg','전신 흡수↑로 발현이 빨라짐 – 최대량 7 → 4.5 mg/kg','출혈↑, 작용시간↓ – 최대량 변화 없음','전신 독성↑ – 최대량 4.5 → 2.5 mg/kg','국소 유지↓ – 최대량 300 → 175 mg'],1,
 '⭐ 강의록 p.66(★): absorption↓↓, keeps LA localized, duration↑↑, systemic toxicity↓↓, bleeding↓↓. p.62: Lidocaine plain 4.5 mg/kg(max 300 mg) → with epi 7 mg/kg(max 500 mg); Bupivacaine 2.5(175) → 3(225). STT 약 51:25 「혈관이 수축이 되고 … 흡수가 … 효과가 계속 늘어났다」. 학습지 epinephrine 문제 2011–2017 매년 출제.',
 ['정답.','흡수는 감소.','출혈↓, 작용시간↑.','독성↓.','bupivacaine plain 값.'],
 H('Epinephrine 같은 가소 컨스트릭터를 … 흡수가 … 국소마취의 효과가 계속 늘어났다','51:25','62·66')),
('Ester·Amide','cg-an-07','강의록 요약 「Local anesthetics: Na⁺ channel block, Ester(혈장) vs Amide(간)」에 맞는 설명은?',
 ['Procaine은 혈장에서, bupivacaine은 간 CYP450에서 대사된다','Lidocaine은 혈장 pseudocholinesterase로 대사된다','Tetracaine은 간 CYP450으로 천천히 대사된다','심부전 환자에서는 ester형의 대사가 가장 크게 떨어진다','Amide형 알레르기는 대부분 PABA 때문이다'],1,
 '강의록 p.57–58·70: Ester(caine 앞에 i 없음 – Procaine, Tetracaine, Cocaine) – 혈장 pseudocholinesterase(빠름), PABA 알레르기 / Amide(i 2개 – Lidocaine, Bupivacaine, Ropivacaine) – 간 CYP450(느림), 간기능 저하·간혈류 감소(심부전) 주의, 알레르기 매우 드묾(methylparaben). 2025 기출 객2(Na⁺ 채널)는 「강조하신 부분은 아닌데 시험으로」 – 요약 슬라이드 줄은 모두 대비.',
 ['정답.','Amide – 간.','Ester – 혈장.','심부전(간혈류↓)은 amide 쪽 주의.','PABA는 ester의 대사산물.'],
 H('Sodium Channel … 대부분은 이 사이토크롬 P450 … 간에서','42:11–45:01','57·58·70')),
]}
