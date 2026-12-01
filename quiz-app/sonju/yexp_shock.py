# 🎓 올해 수업 기준 점검(묶음별) – 「저혈압과 쇼크」 야마(y_shock)
# 'shock' 구역(진영호 출제) → 정태오 11/25 5교시 강의록 「Shock(손주의학) 2026」(86쪽, 11/29 페이지 이미지 전체 확인 → p.N)·STT 「1795581064.4126868」
# 'shockped' 구역(정연준 출제) → 신현백 11/25 3–4교시 강의록 「Shock (소아외과 신현백)」(쪽은 q05_shockped 근거 표기 그대로)·STT 「1125 3교시」 + 정태오 수업
JT='🔎 정태오 강의록 '; SH='🔎 신현백 강의록 '
CLS = {
 # ── 진영호(응급의학과) 구역
 'shk-fluidcl': JT+'p.17 「수액 재소생 전략」(SSC 2021): Balanced crystalloids 권장 – 0.9% NS 다량 시 hyperchloremic metabolic acidosis → LR·Plasmalyte 우선, 교질액 이득 없음, p.14·p.55 동일. STT 약 16:32–18:24 「노말 셀라인 Cl 154… 노말이 아니다」. 학습지 정답 그대로 맞음.',
 'shk-plr10': JT+'p.17–18 「PLR」: 다리 45°(3분), 약 300 mL, SV·CO > 10% 증가 → 양성. STT 약 13:55 「스트로크 볼륨이 10% 이상 증가」. 정답 ② 맞음(신현백 강의록 p.36은 BP 10–15% 상승으로 표현).',
 'shk-plr': JT+'p.17–19: PLR(+) → 수액, NS 대신 balanced, 교질액 불필요, 혈관이 「full」일 때 승압제, 초기 500–1000 mL/5–20분·총 30 mL/kg. 2017 객26 학습지 정답 ①은 해설 내용(PLR)과 어긋남 → ②로 수정.',
 'shk-type': JT+'p.8 「쇼크의 4대 혈역학적 분류」 표(p.26 영문 표 동일): 저혈량 preload↓↓ SVR↑↑ CO↓↓ / 심장성 preload↑↑ SVR↑↑ CO↓↓ / 폐쇄성 preload↓ SVR↑↑ CO↓↓ / 분배성 preload 감소·정상 SVR↓↓↓ CO 증가·혼합(화상 = 저혈량성 원인). STT 약 06:37–08:34. 정답 모두 맞음. 참고: 척수쇼크(spinal shock)는 신경성 쇼크와 다른 개념(STT 약 54:34).',
 'shk-anaph': JT+'p.61–64 「Anaphylactic Shock」(p.42 요약도 같음): 국소 두드러기 → 전신 진행 가능, 60분 이내, 빠를수록 중증, biphasic 최대 20%(3–4h), hoarseness = 후두부종, 재발률 곤충 40–60%·조영제 20–40%·페니실린 10–20%. 정답 모두 맞음.',
 'shk-h1': JT+'p.58 「Hour-1 Bundle」: lactate(>2면 재측정)·항생제 전 혈액배양·광범위 항생제 즉시·저혈압 또는 lactate ≥4면 정질액 30 mL/kg·지속 저혈압에 승압제(MAP ≥65) + STT 약 46:50–47:58: 1-hour bundle – lactate, 항생제 전 혈액배양, broad spectrum 항생제(1시간 이내, 늦어도 3시간), 저혈압에 수액, 안 되면 승압제로 MAP 65. 스테로이드·「배양 확인 후 항생제」는 번들 아님 → 정답 ② 맞음.',
 'shk-ptx': JT+'p.76 「Obstructive Shock – Tension pneumothorax」: no tests needed, needle decompression·chest tube, p.78 그림 midclavicular line 2nd ICS. STT 약 59:16: 미드클라비큘러 라인 2번째 늑간에 라지보어 니들. 정답 맞음.',
 'shk-ne': JT+'p.21 「Vasopressor 가이드라인」: NE 1차, dopamine 사용 강하게 자제. STT 약 21:08 「퍼스트 초이스는 노르에피네프린… 도파는 거의 안 씁니다」. 수액 2 L 후에도 저혈압 → ④ NE. 2017(추가복원) 학습지 정답 ① 도파민은 올해 기준 틀림 → ④로 수정.',
 'shk-rvmi': JT+'p.39 「Treatment of Cardiogenic Shock」: RV infarct – fluids(volume loading), 질산염·이뇨제 피함. p.40 증례 「55세 남성, 짓누르는 흉통·발한·빈맥·차가운 사지」, RV 경색엔 수액 필수·질산염·이뇨제 절대 금기. 정답 ④ 신속 수액 맞음.',
 'shk-auto': JT+'p.2 「Understanding Shock」(p.4 요약): SNS → vasoconstriction(Anrep)·HR↑(Bowditch)·수축력(CO)↑ / RAAS → 수분·Na 보존. STT 약 01:46. 정답 맞음(2021 ① 빈호흡은 반응 목록에 없음).',
 'shk-qsofa': JT+'p.49 「Quick SOFA」: RR ≥22/min·altered mentation·SBP ≤100 + STT 약 44:51: 호흡수·멘탈·혈압 100 이하. 신현백 p.16: RR ≥22·의식변화·SBP ≤100 중 2개. 정답 ① 맞음.',
 'shk-ssc17': JT+'p.21 승압제 표: NE 1차(epinephrine은 NE 실패 시 2차), p.13·22 D(Delivery): Hb ≥7–9, p.23 목표 MAP ≥65, p.17 초기 30 mL/kg(6시간 기준 없음), p.58 배양은 항생제 전 채취만. → 다섯 선지 모두 틀림. 2018은 교수님이 「답 없음」 확인, 2017 학습지 「④?」도 올해 기준 답 없음 → 채점 제외.',
 'shk-egdt': JT+'p.23 재소생 목표 MAP ≥65·ScvO2 >70%, p.24 Endpoints: MAP 65–90·소변 >0.5·CVP 8–12·ScvO2 >70% + STT 약 25:52 「65에서 90… 중심정맥은 10 이상… 산소 포화도 70 이상」 → CVP(복원 「CAP」)–MAP–SvO2 = ①.',
 'shk-ssc12': JT+'p.21 「Vasopressor 가이드라인」: Dopamine 「사용 강하게 자제(부정맥·사망률 증가)」, NE 1차, vasopressin 2차 병용, epinephrine NE 실패 시 2차, p.17·29 수액은 30 mL/kg·대개 2 L(교수님) → 학습지 정답 ① 「저용량 dopamine 신기능 유지」와 ② 「NE·dopamine 중 하나」 모두 올해 기준 틀림 → 채점 제외.',
 # ── 정연준(소아외과) 구역 – 신현백 수업
 'shk-hypo': SH+'p.7–8: 출혈 → HR↑(가장 빠름), BP↓면 이미 대량출혈(Class III 30–40%). 외상·복부팽만·저혈압·빈맥·Hb 8·젖산 산증 → 저혈량(출혈)성. 정답 ① 맞음.',
 'shk-cvp': '🔎 신현백 STT 약 49:53–53:14: 쇄골하정맥은 덜 불편하나 기흉·압박지혈 곤란, 내경정맥은 그 면에서 안전·초음파 잘 보임. 「가장 널리·유지 쉽고 편한」 = 쇄골하 ③ 그대로. 2019 「부작용 가장 적고 성공률 낮은」 외경정맥은 올해 수업에 없음(📚).',
 'shk-drunk': '🔎 올해 수업(신현백·정태오)에 음주 상태 언급 없음 – 학습지(정연준 강의록) 정답 그대로.',
 'shk-ag': '🔎 올해 수업에 AG 계산은 없음(신현백 p.40 염기부족은 시간 관계상 거의 넘어감). 공식 Na − Cl − HCO3로 학습지 정답 그대로 맞음.',
 'shk-first': SH+'p.7 「Bleeding → HR↑」 – 교수님은 출혈을 가장 빨리 반영하는 건 심박수라고 강조(약 15:19–18:42). 선지에 맥박수가 없으므로 학습지 정답(창백한 피부) 유지, 저혈압은 늦은 소견(맞음).',
 'shk-comp': '🔎 올해 수업: 정태오 「Understanding Shock」 SNS 활성(카테콜아민) → 혈관수축·HR↑. 가장 빠른 보상 = adrenergic discharge 그대로.',
 'shk-redis': '🔎 정태오 STT 약 01:46–02:54: 쇼크에서 무조건 먼저 살리는 건 뇌와 심장 – 그쪽 관류 유지를 위해 내장·근골격·신장 혈관 수축. 정답(뇌·심장) 맞음.',
 'shk-gut': '🔎 올해 수업(신현백·정태오)에 「gut = central organ」 언급 없음 – 학습지(정연준 강의록) 정답 그대로.',
 'shk-fluidhv': '🔎 정태오 「Hypovolemic Shock」: crystalloids(NS·LR), balanced 권장, 교질액 불필요, PRBC(O neg). 정답(LR·하트만) 맞음.',
 'shk-allen': SH+'p.31–33: 요골·상완·족배동맥, modified Allen test – 요골·척골 중 막힌 쪽 팔엔 하지 않음(STT 약 47:54 「실습 나오면 꼭 물어보자」). 정답 ① 맞음.',
 'shk-art': SH+'p.31–33 + STT 약 45:16: 보통 radial, 안 되면 brachial. 정답 ② 맞음.',
 'shk-pcwp': SH+'p.22: PCWP는 LA pressure·LV filling pressure 간접 반영, 정상 4–12, >15 좌심 기능부전/과부하. 정답 ③ 맞음.',
 'shk-uo': SH+'STT 약 22:34: 소변량 시간당 0.5 mL/kg 이상(1 mL/kg/h면 잘 나옴) + 정태오 endpoint 소변량 > 0.5 mL/kg/h. 정답(소변량) 맞음.',
 'shk-cvp12': SH+'p.34: CVP >12 cmH2O → 우심 기능부전, 순환혈액량과의 상관관계 떨어짐. 수액 부족은 CVP를 올리지 않음 → 정답 ① 맞음.',
 'shk-brady': '🔎 올해 쇼크 수업엔 서맥 약물 순서 없음(정태오 신경성 쇼크: 서맥엔 atropine·pacemaker). 11/24 정태오 ACLS 서맥 알고리즘도 atropine 먼저 – 정답 ① 그대로.',
 'shk-tx16': '🔎 정태오: 교질액 「더 이상 필요 없다」(약 19:20), NE 1차·dopamine 자제, inotrope는 필요하면 dobutamine. 정답 ③ 맞음.',
 'shk-sirs': SH+'p.14: SIRS – 체온 >38/<36, HR >90, RR >20 or PaCO2 <32, WBC >12,000/<4,000/>10% immature(「요즘 잘 안 쓰지만 항목 기억」). 혈당 없음 → 정답 맞음.',
 'shk-septic': '🔎 정태오 STT 약 41:14: 셉틱 쇼크는 초기에 warm extremities·wide pulse pressure. 수술 후 발열·오한·빈맥·저혈압 + 따뜻한 홍조 → 패혈성(2014는 early) 맞음.',
 'shk-neuro': '🔎 정태오 「Neurogenic Shock」 + STT 약 55:34–56:33: 수액 후에도 BP가 떨어지면 바로 vasopressor(MAP 85–90), 신현백 p.25–26: 저혈압·서맥·따뜻한 사지, 출혈 감별. 정답(norepinephrine) 맞음.',
 'shk-neurotx': '🔎 정태오: 신경성 쇼크는 수액 없어진 게 아니라 혈관 확장 – 수액·승압제, 서맥엔 atropine. 출혈 없으면 혈액 투여 불필요 → 정답 ① 그대로.',
 'shk-def': '🔎 정태오 STT 약 00:45 「적절하게 tissue 내에 oxygen delivery가 잘 안 되는 것」, 신현백 p.3 「조직으로의 관류가 불충분한 상태」. 정답 ④ 맞음.',
 'shk-biochem': '🔎 올해 수업: 정태오 – ATP 고갈·이온펌프 장애·세포 부종·젖산 산증(혐기성 대사). insulin 항진은 수업에 없음 → 학습지 정답 ③ 그대로.',
 'shk-surg': '🔎 정태오 STT 약 06:37: 병원에 오는 쇼크 중 가장 많은 건 분배성(패혈성) 40–50%. 문제는 「외과에서」라 학습지(정연준 강의록 7p) 정답 저혈량성 유지.',
 'shk-dopa': JT+'승압제 표: Dopamine α1(+~+++)·β1(+++)·Dopamine(++) – 용량에 따라 혈관 확장·강심·수축. 정답 ② 맞음(단 올해 기준 dopamine은 사용 자제).',
 'shk-svo2': SH+'p.6 표: 혼합정맥 산소포화도는 네 쇼크 모두 ↓로 표기 – 「항상 증가」 근거는 학습지(정연준 강의록)뿐. 학습지 정답 ⑤ 그대로(🔎 올해 강의록과 다름 – 확인 필요).',
 'shk-headinj': '🔎 올해 수업에 없음 – 학습지(정연준 강의록) 답 그대로.',
 'shk-sepsisdef': '🔎 올해 정의는 Sepsis-3(정태오 강의록·신현백 p.11): 감염에 대한 조절되지 않은 숙주 반응으로 생긴 생명을 위협하는 장기 기능장애 – 학습지 답(SIRS + 감염 초점)은 옛 정의.',
 'shk-cardio': '🔎 정태오: 심장성 쇼크는 preload↑(폐울혈·JVD), 신현백 STT 약 39:19: 목정맥이 불룩 올라오면 심장을 봐야. 학습지 답(수액 시 경정맥 팽대 + 쇼크 지속) 맞음.',
}
EXP = {}

# ✂️ 나뉜 카드 자체 점검(부모 카드와 증례 숫자·상황이 달라 따로 씀)
_HV = SH+'p.7–8: 출혈 → HR↑(가장 빠름), BP↓면 이미 대량출혈(Class III 30–40%). '
EXP['y-shk-hypo-2019'] = {'cls': _HV+'이 해 증례는 60세·음주 언급 없음, BP 70/50·HR 110·RR 28·Hb 8.0, pH 7.30·PaCO2 28·HCO3 18·lactate 24, Na 135·K 5·Cl 90(2021은 65세·음주·pH 7.20·HCO3 16·Na 130·K 4). 외상·복부팽만·저혈압·빈맥·Hb 저하·젖산 산증 → 저혈량(출혈)성 ① 그대로.'}
EXP['y-shk-hypo-2018'] = {'cls': _HV+'2018 (1–5번 공통) 증례: 60세·음주 언급 없음, BP 70/50·HR 110·RR 28·Hb 8.0, pH 7.30·PaCO2 28·HCO3 18·lactate 24, Na 135·K 5·Cl 90(2021은 65세·음주·pH 7.20·HCO3 16). 같은 증례의 객6 AG = 135 − 90 − 18 = 27. 외상·복부팽만·저혈압·빈맥·Hb 저하·젖산 산증 → 저혈량(출혈)성 ① 그대로.'}
EXP['y-shk-brady-2012'] = {'cls': '🔎 이 해는 「EKG 모니터링 도중」 서맥(다른 해는 「대장암 수술 후」) – 상황만 다르고 묻는 것은 같음: 맥박 40·BP 90/60 서맥 → 1차 atropine. 올해 쇼크 수업엔 서맥 약물 순서 없음(정태오 신경성 쇼크: 서맥엔 atropine·pacemaker), 11/24 정태오 ACLS 서맥 알고리즘도 atropine 먼저 – 정답 ① 그대로.'}
EXP['y-shk-septic-2013'] = {'cls': '🔎 이 해는 「위암 근치적 위아전절제술 후 5일째」(2015는 대장암 저위전방절제술) – 수술만 다르고 소견 같음. 정태오 STT 약 41:14: 셉틱 쇼크는 초기에 warm extremities·wide pulse pressure. 수술 후 발열·오한·빈맥·저혈압 + 따뜻한 홍조 → 패혈성 ④ 그대로.'}
EXP['y-shk-septic-2011'] = {'cls': '🔎 이 해는 「60세」·저위전방절제술 후 5일째(2015는 65세) – 나이만 다르고 소견 같음. 정태오 STT 약 41:14: 셉틱 쇼크는 초기에 warm extremities·wide pulse pressure. 수술 후 발열·오한·빈맥·저혈압 + 따뜻한 홍조 → 패혈성 ④ 그대로.'}
EXP['y-shk-plr-2020-객48'] = {'cls': JT+'p.17–19: PLR(+) → 수액, NS 대신 balanced, 교질액 불필요, 혈관이 「full」일 때 승압제, 초기 500–1000 mL/5–20분·총 30 mL/kg. 이 복원본은 ⑤가 「시간당 20 mL/kg」(객46은 10 mL/kg) – 2018 학습지 해설엔 「20 mL/kg라고 수업·피드백 때 말씀」 기록도 있으나 2019·2020 해설은 교수님이 「30 mL/kg」라고 하셨다고 하고, 올해 강의록도 30 mL/kg·500–1000 mL/5–20분이라 ⑤는 틀림 → 학습지 정답 ① 그대로.'}
