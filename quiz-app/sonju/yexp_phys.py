# 🎓 올해 수업 기준 점검(11/30 5–6교시 김소은 「물리적 손상」 강의록 96쪽·STT 5교시 01:42–50:43·6교시 00:00–37:34) – 물리적 손상 야마 전부.
# phys(이번 수업 주제)는 강의록 페이지·STT로 다시 확인, phys2(동상·열질환·전기·저체온·교상·광견병)는 아직 정태오·윤재철 수업 전이라 「확인 필요」.
_PRE = '🔎 이번 김소은 수업(11/30)에서 다루지 않은 주제 – 정태오·윤재철 교수님 수업(아직 전)에서 확인 필요. 학습지 정답 그대로 둠.'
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
for _f in ['phys-frost','phys-frostfield','phys-frostgr','phys-frost15','phys-frostworst','phys-frostmass','phys-frostwrong','phys-hunter',
           'phys-heatexh','phys-heatstroke','phys-heatcramp','phys-heatstrokex','phys-heatloss','phys-elec','phys-hypovf','phys-hypovf29',
           'phys-snakefa','phys-snakeband','phys-snakeg1','phys-snakecoag','phys-snakemisc','phys-snakeshock','phys-snakepep','phys-snakehyal',
           'phys-snakeuo','phys-snakefield','phys-rabies']:
  CLS[_f] = _PRE
CLS['phys-snakeg1'] = _PRE + ' ⚠️ 같은 문제(경한 국소부종 grade 1)의 학습지 정답이 해마다 ①(항생제·파상풍: 2023·2021·2017) / ②(antivenin: 2016·2014·2012·2011·2010)으로 갈림 – 정태오 교수님 「야마에 답이 틀린 문제가 있는데 매년 답이 안 고쳐지는 문제가 있다」(2017 해설).'
EXP = {}
# 🔎 윤재철 12/1 「익수 및 질식」(2025 한국 CPR 가이드라인) 메모 – 정답은 그대로, 구조자에 따라 순서가 다르다는 점만 덧붙임.
CLS['phys-drown'] += ' 🔎 윤재철 12/1: 강의록 「2026.12.01. 익수 및 질식」 p.29 – 익수에 대응하는 일차반응자·응급의료종사자는 「인공호흡부터」 시작하는 CPR이지만, 인공호흡 훈련된 일반인은 가슴압박부터 시작하는 표준 CPR, 교육 못 받았거나 꺼리면 가슴압박소생술(STT 약 30:54). 문제에 구조자가 정해져 있지 않으면 「흉부압박부터」 선지가 일반인에게는 맞을 수 있음 – 교수님 예시 문제(p.34)는 「응급의료종사자로서」를 명시. 일상적 복부 밀어내기·경추 고정 안 함, AED는 CPR 후 신속히(p.29–30)는 같음.'
