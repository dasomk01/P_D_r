# 🎓 올해 수업 기준 점검(11/30 5–6교시 김소은 「물리적 손상」 강의록 96쪽·STT 5교시 01:42–50:43·6교시 00:00–37:34) – 물리적 손상 야마 전부.
# phys(이번 수업 주제)는 강의록 페이지·STT로 다시 확인, 구역 env(예전 phys2: 동상·열질환·전기·저체온·교상·광견병)는 12/1 정태오 강의록·STT로 다시 점검(아래).
CLS = {
 'phys-dcs': '🔎 강의록 p.28 Tx of Decompression Illness(supine – not Trendelenburg, 100% O2, IV fluid, rapid recompression), p.29 같은 증례(2025 객66과 문제·선지 동일), p.92 요약·STT 5교시 약 26:15–27:14 「적절한 처치는 신속 재가압입니다… 잠수병에서 가장 중요한 건 신속 재가압」 → 학습지 정답(재가압) 그대로 맞음.',
 'phys-age': '🔎 강의록 p.19–20 동맥 가스색전증(CAGE – stroke syndrome, 빠른 상승 후, immediate recompression; 폐 압력손상 상황의 신경학적 증상은 모두 AGE로 치료)·STT 5교시 약 18:37–20:35 「혈전이 가서 막았냐, 에어가 가서 막았냐의 차이… 바로 하이퍼바릭 챔버」 → 정답 ① 재가압 그대로.',
 'phys-dcslaw': '🔎 강의록 p.4–9 기체 법칙(보일 P1V1=P2V2, 달튼 분압의 합, 헨리 분압↑ 용해도↑; 상승 시 용적 증가 → 압력손상, 용해도 감소 → bubble = 감압병)·STT 5교시 약 03:32 「보일 달톤 헨리… 오늘 듣고 잊어버리세요」, 약 49:23 「달톤의 법칙을 외우거나 절대 그럴 필요가 없다」 → 2022 객36 헨리-재가압 그대로. 2020 객17은 보일(용적)·헨리(용해도) 두 해석이 다 돼 채점 제외. ⚠️ 교수님이 법칙 암기는 필요 없다고 함.',
 'phys-boyle': '🔎 강의록 p.17 Pulmonary barotrauma X선(종격동·목 연조직 공기)과 같은 사진, p.14–16 상승 시 폐포 확장 → 파열(보일)·STT 5교시 약 14:12–16:02 → 정답 ② 보일 그대로.',
 'phys-gaslaw': '🔎 강의록 p.6(분압 상승, 분율 일정)·p.9(잠수 – 폐쇄 공간 용적 감소·분압 증가·용해도 증가, 상승 시 반대)·p.15 → 정답 ④ 그대로.',
 'phys-ear': '🔎 강의록 p.11(중이 압착 – 보존적 치료: 진통제·decongestant, 고막 파열 시 항생제)·STT 5교시 약 10:18 「진통제 주고… 가라앉히는 약」, 약 13:15 「보통 쉬거나 바다에 다시 안 들어가면 좋아지게」 → 귀 통증만이면 재가압 아님, 학습지 정답 ④ 면밀한 관찰 그대로 둠.',
 'phys-dcsrisk': '🔎 감압병 유발요인(비만·국소 손상·과격한 운동·찬물)은 올해 강의록·STT에 없음 → 학습지 정답 그대로(📚학습지에만).',
 'phys-amsprev': '🔎 강의록 p.42 Prevention of AMS: prophylactic acetazolamide – 24시간 전 시작, 고지대 처음 2일 지속, 재발 시 재시작 / p.49 표(acetazolamide AMS 예방·치료)·STT 5교시 약 34:48·42:01·47:31 「고산병 치료제 주세요 라고 하면… 아세타졸아마이드」 → 정답 acetazolamide 그대로.',
 'phys-ams2800': '🔎 강의록 p.50 같은 증례(2018 객29와 문제·선지 동일)·p.41·48 「None of these agents is as effective as oxygen administration or descent」·STT 5교시 약 48:30 「답은 네, 3번이에요. 내려가라고 얘기해야 합니다」 → 학습지 정답(신속하강) 그대로.',
 'phys-accl': '🔎 강의록 p.33–35 고도순응(환기↑·HCO3 배설↑ 4–7일, EPO 2시간 내↑, 말초정맥수축 → ADH·알도스테론 억제 → 이뇨↑, SV 초기↓·HR↑, 폐혈관 수축 → HAPE, 수면 III·IV↓·arousal↑), p.38 뇌 vasodilation·STT 5교시 약 31:58–39:15 → 학습지 정답 모두 그대로 맞음.',
 'phys-amssx': '🔎 강의록 p.37(AMS: headache, GI, dizziness, sleep disturbance), p.39(진행하면 ataxia·의식변화 → HACE)·STT 5교시 약 39:15 → 2012·2011 confusion ④ 그대로. 2010(gait disturbance 버전)은 학습지 ③ → ④로 수정(ansfix).',
 'phys-drown': '🔎 강의록 p.67 같은 증례(2021 객29와 문제·선지 동일)·p.54 ABC·경추(0.5%)·p.60 rescue breathing, 복부밀치기 권장 안 함·p.61 구조호흡 2회 → 맥박 → 압박·p.94 요약·STT 6교시 약 19:48 「가장 기도를 확보하고 구조(호흡)」 → 학습지 정답 그대로.',
 'phys-drown1st': '🔎 강의록 p.60 「Immediate provision of ventilation – first and most important treatment of the drowning」·p.61·STT 6교시 약 13:44·14:44 → 정답 구조호흡 그대로.',
 'phys-cspine': '🔎 강의록 p.54 「Cervical spine injury is rare (0.5%) in drowning unless there is a history of diving, falling… Use cervical spine precautions if the history warrants it」·STT 6교시 약 09:03 → 다이빙 경추손상 의심이면 경추 보호, 정답 ④ 그대로.',
 'phys-nuke': '🔎 강의록 p.72(Triage – 급성 의학적 상태, 오염은 즉시 생명 위협 아님)·p.73(1. 생명 위협 손상 2. 외부 오염 3. 내부 오염 4. 외부 피폭)·p.75 증례·p.96·STT 6교시 약 24:30–26:51 「1, 2, 3, 4의 순서로 본다 정도 기억해가세요」, 약 36:03 「트리아지는 환자의 중증도에 따라」 → 다발성 외상·쇼크 환자 우선. 2015 객36 학습지 ②(호흡·맥박 없는 환자)만 ⑤로 수정(ansfix).',
 'phys-lympho': '🔎 강의록 p.71·74·76(같은 증례)·96 – 림프구 급감이 hallmark·가장 이른 지표(8시간 이내)·STT 6교시 약 23:31 「수년간 내려오던 족보고요. 이게 나오진 않을 거예요」(그래도 요약 약 36:03 「림프구가 가장 먼저 없어지고」) → 정답 림프구 그대로.',
 'phys-jelly': '🔎 강의록 p.87–88: 바닷물로 헹굼, 식초·알코올·수돗물은 독침 발사 증가로 사용 금지, 온수 담금·STT 6교시 약 33:18–34:14 「바닷물로 세척… 식초 같은 거 쓰면 안 돼요」 → 선지 중 바닷물과 가장 가까운 ④ 생리식염수 그대로(올해 강의록엔 생리식염수라는 말은 없음).',
}
# ── 구역 env(예전 phys2) – 12/1 1–2교시 정태오 「environmental injury」 강의록(125쪽)·STT(00:00–01:14:02)로 다시 점검 ──
_E = '🔎 정태오 12/1 강의록 「environmental injury」 '
_S = ' · STT 12/1 1–2교시'
CLS.update({
 'phys-frost': _E+'p.45 Field: friction massage ×, dry heat ×, rapid field rewarming 40~42°C water(field rewarming rarely practical) / p.46 ED thaw 40~42°C 10~30분 / p.47 clear blister No touch, hemorrhagic blister debridement'+_S+' 약 19:11–21:06 「프릭션 마사지… 효과가 없고」, 「드라이 히트는 별로」 → 40–42°C 물(2025·2021 ④, 2022·2017 ①, 2016·2014·2012·2011 ③) 그대로. 2010 객53(따뜻한 물 선지 없음) ① 「그대로 두고 하산」도 p.45 「Field rewarming – rarely practical, not recommended」와 맞음.',
 'phys-frostfield': _E+'p.45 friction massage ×, rapid rewarming 40~42°C / p.46 해동은 10~30분 → ③(42°C 급속 난온) 그대로. ⚠️ 선지의 「30~60분」은 올해 강의록(10~30분)과 다름 – 다른 선지가 모두 틀려 정답은 그대로.',
 'phys-frostgr': _E+'p.42 1도 홍반·부종·hyperemia / 2도 홍반·부종·vesicle / p.43 3도 hemorrhagic blister·skin necrosis / 4도 deep layer damage'+_S+' 약 19:11 → 홍반+수포 2도, 괴사 3도 그대로.',
 'phys-frost15': _E+'p.32–47(분류·field·thaw·post-thaw) – 선지 복원 안 됨, 채점 없음.',
 'phys-frostworst': _E+'p.43 Fourth – deep layer damage, little edema, mottled·cyanotic, dry black mummified → ⑤(부종 별로 없음·나무 만지는 느낌) 그대로.',
 'phys-frostmass': _E+'p.45 friction massage – not effective, increase tissue loss / immobilization → 틀린 것 ① 마사지 그대로. (③ 「30~60분」은 올해 강의록 10~30분)',
 'phys-frostwrong': _E+'p.36 chilblain 만성 노출 / p.37 trench foot 군인·뱃사람 / p.41 frostnip 재가온 시 정상화 / p.39 hunting response – to protect extremities / p.47 clear blister – No touch!!'+_S+' 약 21:06 → 틀린 것 ⑤ 그대로.',
 'phys-hunter': _E+'p.39 Hunting response – to protect extremities, below 10°C vasodilatation and vasoconstriction(5~10 min cycle)'+_S+' 약 17:19 「바스 딜라테이션과 컨스트릭션이 계속 교대로」 → ①(체온유지 위한 수축)·③(소동맥 확장) 모두 강의록 설명과 딱 맞지 않음 → 사용자 검증으로 ③(소동맥 확장 = cold-induced vasodilation) 채점(ansfix_user).',
 'phys-heatexh': _E+'p.81–82 heat exhaustion – core <40°C, weakness·fatigue·frontal headache·vertigo·nausea, No CNS symptoms / p.85 heat stroke >40°C·CNS·anhidrosis / p.80 heat cramp 근육연축'+_S+' 약 48:28 → ③ heat exhaustion 그대로.',
 'phys-heatstroke': _E+'p.85 classic – core >40°C, CNS dysfunction, anhidrosis'+_S+' 약 50:20–51:15 → 41.2°C·혼수 ④ heat stroke 그대로.',
 'phys-heatcramp': _E+'p.80 heat cramp – painful, involuntary, spasmodic contraction(calves·thigh·shoulder)'+_S+' 약 46:36 → ① 열경련 그대로. 열테타니·열피로는 강의록에 없음.',
 'phys-heatstrokex': _E+'p.85 >40°C / p.94 NS·LR 250 mL/h(5DW 아님) / p.89 tachycardia·hyperventilation·hypotension / p.102 overshoot hypothermia – rectal 40°C면 중단'+_S+' 약 55:51 「오버슈트… 하이포서미아… 조심」 → ③ 그대로.',
 'phys-heatloss': _E+'p.49·68 radiation 55~65%, conduction 2~75%, convection 10%, respiration 2~9%, evaporation 20~27%'+_S+' 약 22:42 → shivering(열 생산) ① 그대로.',
 'phys-elec': _E+'p.106 Type of circuits – AC > DC, amperage(let-go 6~9 mA) / p.108 VF 70~4000 mA / p.116 low-voltage AC 사망 원인 VF'+_S+' 약 56:43–59:39 「AC가 훨씬 더 안 좋죠」 → 틀린 것 ③ 그대로. (⑤ 소변 알칼리화는 올해 강의록엔 없고 p.111 수액 부하만)',
 'phys-hypovf': _E+'p.67 VF – 1 shock → if unsuccessful, focus on continuing CPR, <30°C면 재가온 전 전환 안 될 수 있음'+_S+' 약 35:54–37:54 「퍼스트 샷만 합니다… 리워밍에 더 포커싱」 → ③ 제세동 후 재가온 그대로.',
 'phys-hypovf29': _E+'p.67 dysrhythmia – resistant to atropine·pacing·countershock, VF 1 shock 후 CPR 지속 / p.62 사망 판정 기준 신뢰 못함'+_S+' 약 33:07 「32도 이상 올라갔는데도 계속 어레스트… 그때는 멈출 수」 → ② 즉시 제세동 후 CPR 그대로.',
 'phys-snakefa': _E+'p.24 immobilization below heart / p.25 suction·incision dangerous / p.27 tourniquets not indicated / p.21 grade 2부터 antivenum(전신 증상 grade 3)'+_S+' 약 07:46–11:30 → ④ 그대로.',
 'phys-snakeband': _E+'p.25 suction·incision dangerous, ice therapy × / p.27 tourniquets – not indicated, constriction band – may useful'+_S+' 약 11:30–12:30 「손가락 하나가 왔다 갔다 할 수 있을 정도」 → ⑤ 그대로.',
 'phys-snakeg1': _E+'p.21 grade 2(점상출혈) 옆 「→ antivenum」 필기'+_S+' 약 06:51–07:46 「그레이드 2부터 안티베이넘을 쓸 생각을 해야 됩니다. 그레이드 1까지는 생각 지켜볼 수는 있겠습니다마는 그레이드 2부터는 안티베이넘을 써라. 그래서 그렇다고 해서 그레이드 1부터는 쓰지 않냐 또 그렇지는 않습니다」 → grade 1(경한 국소부종)에서 ① 항생제·파상풍(2023·2021·2017 학습지 답)과 ② antivenin(2016·2014·2011·2010 학습지 답)을 올해 수업이 가르지 않음 – 강의 뱀교상 부분엔 「항생제·파상풍」이란 말 자체가 없음. 그래서 이 묶음은 모두 채점 제외(ansfix_memo3.py), 「관찰 후 결정」 선지가 있는 정연준 버전(2016 객20·2012 객78)도 ①/②/⑤가 갈려 채점 제외.',
 'phys-snakecoag': _E+'p.8 국내 독사 혈액독 – 응고장애 / p.21 grade 4 DIC / p.23 coagulopathy / p.28 antivenin'+_S+' 약 04:22 → ① 항독소 그대로.',
 'phys-snakemisc': _E+'p.4 두경부 – 세척·변연절제 후 1차 봉합(손만 개방) / p.7 팔다리 3~5일 관찰 후 봉합 / p.17 25% 이상 증상 없음(fang mark만으로 확진 못 함) / p.28 end point – stop of progression or improvement'+_S+' 약 13:24 「진행이 멈추거나 증상이 좋아지거나… 정해진 건 없습니다」 → ④ 그대로.',
 'phys-snakeshock': _E+'p.20 저혈압과 쇼크 – 혈관외 누출로 인한 저혈량증 → ① hypovolemic 그대로.',
 'phys-snakepep': _E+'p.12–15 뱀독 성분(단백질 – 혈관 내피 손상, 펩티드 – 「신경독·혈액독… 구분하는 것은 큰 의의가 없다」, 단백분해효소 – 혈관 투과성 변화로 부종)'+_S+' 약 05:16 「단백질, 펩타이드 이런 것들이… 아실 필요는 없죠」 → 학습지 정답(peptides) 그대로 두나 올해 강의록으론 protease도 부종 설명이 있어 애매(📚 예전 정연준 해설 기준). 교수님이 「아실 필요 없다」고 함.',
 'phys-snakehyal': _E+'p.14 표에 히알루론산분해효소가 있다는 것만 – spreading factor 설명은 올해 강의록에 없음(📚 학습지 기준) → ④ 그대로.',
 'phys-snakeuo': '🔎 쇼크 수액 반응 지표(소변량)는 올해 정태오 강의록 뱀교상 부분엔 없음(예전 정연준 쇼크 강의록 근거) → 학습지 정답 ③ 그대로(📚 학습지에만).',
 'phys-snakefield': _E+'p.24 retreat beyond striking range, remain calm, immobilization, activity minimal, transport / p.25 suction·incision·ice × / p.27 tourniquet ×'+_S+' 약 07:46–08:42 → 2011 ④(세척·부목 고정), 2010 ④(빨리 후송) 그대로.',
 'phys-rabies': _E+'p.6–7 광견병 – 최소 10일 관찰, 인혈청 백신 면역제'+_S+' 약 01:47–03:24 「10일 정도 관찰하면… 개가 먼저 증상」, 발생 지역(휴전선 위쪽) 아니면 관찰 → HDCV·HRIG 용량·횟수·부위는 올해 강의록에 없음(📚 학습지·예전 정연준 기준) → 학습지 정답 그대로.',
})
EXP = {}
# 🔎 윤재철 12/1 「익수 및 질식」(2025 한국 CPR 가이드라인) 메모 – 정답은 그대로, 구조자에 따라 순서가 다르다는 점만 덧붙임.
CLS['phys-drown'] += ' 🔎 윤재철 12/1: 강의록 「2026.12.01. 익수 및 질식」 p.29 – 익수에 대응하는 일차반응자·응급의료종사자는 「인공호흡부터」 시작하는 CPR이지만, 인공호흡 훈련된 일반인은 가슴압박부터 시작하는 표준 CPR, 교육 못 받았거나 꺼리면 가슴압박소생술(STT 약 30:54). 문제에 구조자가 정해져 있지 않으면 「흉부압박부터」 선지가 일반인에게는 맞을 수 있음 – 교수님 예시 문제(p.34)는 「응급의료종사자로서」를 명시. 일상적 복부 밀어내기·경추 고정 안 함, AED는 CPR 후 신속히(p.29–30)는 같음.'

# ✂️ 나뉜 카드 자체 점검(부모 카드와 증례가 달라 따로 씀)
EXP['y-phys-ams2800-2016'] = {'cls': '🔎 이 해는 「해발 2,400 m」(2018 객29·강의록 p.50 증례는 2,800 m) – 나머지 증상(피곤·기침·호흡곤란·빈맥감·어지럼)과 선지는 같음. 강의록 p.41·48 「None of these agents is as effective as oxygen administration or descent」·STT 5교시 약 48:30 「답은 네, 3번이에요. 내려가라고 얘기해야 합니다」 → 신속하강 ③ 그대로.'}
EXP['y-phys-frost-2021'] = {'cls': _E+'p.45 Field: friction massage ×, dry heat ×, rapid rewarming 40~42°C water / p.46 ED thaw 40~42°C 10~30분 / p.47 post-thaw: clear blister No touch, hemorrhagic blister debridement, penicillin G 고려'+_S+' 약 19:11–21:06. 이 해는 「검붉은 수포」(학습지 219쪽 원문, 2025는 「맑은 수포」) = 출혈성 수포·깊은 동상(학습지 해설 grade 3) – 그래도 「처음에」 할 처치는 40°C 물 급속 해동 ④, 수포 처치·항생제는 해동 후. 학습지 정답 ④ 그대로.'}
EXP['y-phys-heatexh-2012'] = {'cls': _E+'p.81–82 heat exhaustion – core <40°C, weakness·fatigue·frontal headache·vertigo·nausea, No CNS symptoms / p.85 heat stroke >40°C·CNS·anhidrosis / p.80 heat cramp 근육연축'+_S+' 약 48:28. 이 해는 「가벼운 두통과 무력감」(오심·구토 없음, 지붕 작업 아님) – 체온 37.4°C·의식·지남력 정상·근육통 없음·점막 건조 → heat exhaustion ③ 그대로(무력감·두통도 p.81–82 증상).'}
_SG = _E+'p.21 grade 2(점상출혈) → antivenum(필기 표시)'+_S+' 약 07:46 「그레이드 2부터 안티베이넘… 그레이드 1까지는 지켜볼 수는 있겠습니다마는… 그레이드 1부터는 쓰지 않냐 또 그렇지는 않습니다」. '
EXP['y-phys-snakeg1-2014'] = {'cls': _SG+'이 해는 「5세」(부모 2016 객19는 52세) – 등급은 나이가 아니라 국소 소견으로 정함: 2군데 fang wound·경한 국소부종·신경혈관검사 정상·전신 증상 없음 = grade 1. 학습지 기록은 ② – grade 1에서 ①/②를 올해 수업이 가르지 않아 채점 제외(ansfix_memo3.py).'}
EXP['y-phys-snakeg1-2011'] = {'cls': _SG+'이 해는 「5세·살모사·손」(부모 2016 객19는 52세) – 등급은 나이가 아니라 국소 소견으로 정함: 경한 국소부종·신경혈관검사 정상·전신 증상 없음 = grade 1. 학습지 기록은 ② – grade 1에서 ①/②를 올해 수업이 가르지 않아 채점 제외(ansfix_memo3.py).'}
EXP['y-phys-snakeg1-2010'] = {'cls': _SG+'이 해만 「주위로 심한 국소부종」·「fang mark」(다른 해는 「경한 정도의 국소부종」) – 국소에 그치면 grade 1(①), 부종이 심해 grade 2 이상으로 보면 ② antivenin(학습지 답)이라 해석이 갈려 채점 제외(ansfix_memo3.py).'}
