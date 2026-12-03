# 🎓 올해 수업 기준 점검(12/3 5교시 김연동 「흡입마취제, 국소마취제」 강의록 70쪽·STT 00:02–57:16; 6교시 녹음 없음) – 전신·부위마취 야마 전부. 묶음별(CLS) + 카드별(EXP).
# 김연동 교수님 이 과목 수업은 11/26 1–2(수혈)·12/3 5–6(이 수업)뿐 – 강의록에 없는 주제는 「올해 수업 범위 밖/다른 시간」(마취 전 관리·환자감시·마취 후 합병증 등은 다른 교수님 시간).
_OUT='🔎 올해 수업 범위 밖/다른 시간 – 김연동 12/3 강의록(70쪽)·STT에 없음(이후 김연동 수업도 없음). 학습지 기준 정답 유지: '
CLS = {
 'anes-inh': '🔎 강의록 p.39 「Higher MAC → Lower potency」·p.70 「MAC↓ = 강한 약」, p.40–41 「Lower blood solubility → rapid onset & recovery」, p.46 sevoflurane 「소아 마스크 흡입유도에 가장 많이 사용」(빨강), STT 약 27:59(흡입 → 폐)·31:32. → 학습지 ② 그대로 맞음.',
 'anes-lamech': '🔎 강의록 p.54–56 Voltage gated Na⁺ channel block, 비이온형(지용성)이 막 통과·이온형이 세포 안 Na⁺ channel 결합, p.66 epi 혼합 → 작용 연장(국소마취제 자체는 혈관 확장), STT 약 42:11–43:09. → 2025 ②·2011 주관식 Sodium channel 그대로 맞음.',
 'anes-total': '🔎 올해 강의록에 전척추마취 슬라이드는 없음(학습지 이준호 강의록). 다만 p.67 LAST 심혈관 독성은 Early 고혈압·빈맥 → Mid 저혈압 → Late 서맥 순이고 CNS 초기 증상(입 주위 저림·금속맛)이 먼저 – 처음부터 저혈압·서맥·호흡곤란·의식소실인 이 증례는 높은 차단(전척추마취) 쪽. → 학습지 ① 유지.',
 'anes-nach': '🔎 강의록 p.54–55 Voltage gated Na⁺ channel block(STT 약 42:11 「Sodium Channel」) → 주관식 정답 Sodium channel 그대로 맞음.',
 'anes-mh': '🔎 강의록 p.47(★) Malignant Hyperthermia: triggering inhaled anesthetics + succinylcholine, ETCO2↑(가장 이른 징후)·HR↑·masseter rigidity·Temperature↑↑, STOP offending agent, 100% O2 과환기, Dantrolene 2.5 mg/kg IV(빨강), STT 약 38:14–40:49. → 학습지 ④ 그대로 맞음.',
 'anes-mac': '🔎 강의록 p.38(★)·39: 1 MAC = standardized noxious stimuli(surgical skin incision)에 50% 환자가 움직이지 않는 폐포 내 가스 농도, ED50, STT 약 29:39–30:33. → 2021·2020·2018 모두 ① 그대로 맞음.',
 'anes-cuff': _OUT+'커프 길이 80%·폭 40%(「마취 중 환자감시」 내용, 이정우 2021).',
 'anes-spci': _OUT+'중추신경축 차단 금기 목록(이정우 2021). 참고: 11/26 김연동 수혈 강의록 p.9 「경막외 마취·척추마취 80,000/μL 이상」 → ④ 혈소판 45,000은 금기 쪽이 맞음.',
 'anes-sevo': _OUT+'흡입마취제 혈역학·호흡·신장 효과 표(이정우 2020). 올해 강의록 sevoflurane은 p.46(MAC·B/G·기도자극·bronchodilator·compound A·emergence agitation)만.',
 'anes-pdph': '🔎 강의록 p.69(★): Risk 젊은 연령·여성·임신·굵은 바늘·cutting needle, pencil-point(Whitacre·Sprotte) 위험↓, Onset 대개 12–72시간(대부분 48시간 이내), 체위성 두통(앉거나 서면 악화·누우면 호전), Treatment 수액·진통제·caffeine → Epidural blood patch(자가혈 약 15–20 mL), STT 약 54:57–55:49. → 2021 ③·2020 ④·2018 ② 그대로 맞음. 🔎 발생 시점이 학습지 「24–72시간」 → 올해 「12–72시간(대부분 48시간 이내)」으로 다름 – 어느 쪽이든 「24시간 이내에 주로」는 틀린 선지.',
 'anes-pdphdx': '🔎 강의록 p.69(★)·p.70 Summary 「PDPH: 체위성 두통 → Epidural blood patch」, STT 약 55:49 「그냥 앉아 있으면 … 두통이 생기는 거죠. 가만히 누워 있으면 이게 호전」. → 2017·2016 ⑤, 2014·2011 주관식 PDPH 그대로 맞음.',
 'anes-pdphtx': '🔎 강의록 p.69: 지속·심할 때 → Epidural blood patch(자가혈 약 15–20 mL – 학습지는 10–20 mL), p.70 Summary. → 주관식 정답 Epidural blood patch 그대로 맞음.',
 'anes-epi': '🔎 강의록 p.66(★) Local Anesthetic + Vasoconstrictor: epi → absorption↓↓·localized·duration↑↑·systemic toxicity↓↓·bleeding↓↓, p.60 lidocaine epi 1:200,000 → 1–1.5 hr, STT 약 47:03·51:25(1시간 → 2시간). → 모든 해 Epinephrine 그대로 맞음.',
 'anes-epiadv': '🔎 강의록 p.66 장점 목록(흡수↓·국소 유지·작용시간↑·전신독성↓·출혈↓)에 ①②④ 있음, ③ intensity↑는 올해 목록엔 없으나 학습지(임형선·손지선 강의록) 장점. ⑤는 복원 안 됨(「혈관내 주입시 효과적」 느낌) → 학습지 ⑤ 유지.',
 'anes-diff': '🔎 강의록 p.65(★) 차단 순서 Autonomic → Pain·Temp → Touch·Pressure → Motor, 감수성 B > C ≈ Aδ > Aγ > Aβ > Aα, STT 약 49:42–50:32 「autonomic이 가장 먼저 … 운동신경은 … 회복은 반대로」. → 학습지 ⑤ 그대로 맞음(보기는 복원자 임의 복원).',
 'anes-ivla': '🔎 강의록 p.60 Lidocaine: Anti-arrhythmic, anticonvulsant, analgesic effect IV / p.56 pKa 7.9 → 빠름(bupivacaine 8.1 느림). Chloroprocaine은 올해 강의록에 없음. 다만 p.60은 lidocaine을 「Moderate onset」으로 적음. → 2017 ② 유지.',
 'anes-n2o': '🔎 강의록 p.45: N2O 1 MAC = 104% → 단독으로는 충분한 마취심도 불가(보조제로 사용), STT 약 36:27 「단독으로는 쓰기는 어렵지만 요즘에는 보조제로」. → 학습지 ① 그대로 맞음.',
 'anes-asthma': '🔎 올해 강의록 p.12·48 분류도의 Limb blocks – Brachial plexus blocks, STT 약 12:05 말초신경을 초음파로 「몸의 부분 부분만」 마취. 손가락(상지) 수술 = 상완신경총 차단. 학습지에 같은 2015 증례가 두 번 복원(객14 정답 ① 척추마취 / 객26 정답 ⑤ 상완근 신경총).',
 'anes-dur': '🔎 강의록 p.61–62: Bupivacaine long(PNB 4–6 h, lidocaine의 2–3배) > Lidocaine moderate(1–2 h). Chloroprocaine(short)은 올해 강의록에 없음(학습지 표). → 학습지 ① 그대로 맞음.',
 'anes-regional': _OUT+'부위마취 적응·금기(고성훈·임형선). 기도확보가 어려운 환자 → 부위마취 고려(①), 나머지는 금기. 참고: 강의록 p.65 「척추·경막외마취: 교감신경 차단 → 혈관확장·저혈압이 가장 먼저」 – 저혈량·판막협착이 금기인 이유와 연결.',
 'anes-height': '🔎 강의록 p.59: hyperbaric 용액은 중력 방향(아래)으로 → 「환자 체위로 마취 범위를 조절」(앉은 자세 → saddle block, 앙와위 → T4–T6), STT 약 45:52–46:36. → 학습지 ③ 체위 그대로 맞음.',
 'anes-cspine': _OUT+'척추 수술 마취법(고성훈 2012, 교과서 근거). 대부분의 척추 수술은 전신마취 → ④.',
 'anes-absorb': _OUT+'주사 부위별 전신 흡수(intercostal > caudal > epidural > brachial plexus > sciatic femoral, 임형선 2012). 올해 강의록은 「최대용량 준수·나누어 주입·흡인 확인」(p.62·68)까지만.',
}
EXP = {
 'y-anes-ivla-2016': {'cls': '🔎 강의록 p.60 lidocaine IV(항부정맥·항경련·진통) – 「정맥투여도 가능」은 lidocaine. Chloroprocaine은 올해 강의록에 없음. ⚖️ 학습지 정답이 「②? ③?」로 확정되지 않았고 ④ 선지도 복원 안 됨 → 채점 제외(2017 같은 문제는 ②).'},
 'y-anes-asthma-2015': {'cls': '🔎 올해 강의록 p.12·48 Limb blocks – Brachial plexus blocks. 척추마취는 하복부·하지·회음부용이라 손가락 수술 마취가 안 됨. ⚖️ 학습지 정답 ①(척추마취)은 같은 증례의 다른 복원(2015 객26 정답 ⑤ 상완근 신경총 마취)과 충돌, ④⑤ 선지 복원 안 됨 → 채점 제외.'},
 'y-anes-asthma-2015-객26': {'cls': '🔎 강의록 p.12·48 분류도 Brachial plexus blocks, STT 약 12:05 말초신경·초음파 부위마취. 조절 안 되는 천식 → 기도 조작(전신마취) 피하고 상지 수술 → 상완신경총 차단. → 학습지 ⑤ 그대로 맞음.'},
}
