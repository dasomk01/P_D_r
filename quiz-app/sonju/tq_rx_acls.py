# 정태오 R형(모두 고르기) 변형 – ACLS(11/24 1–2교시). 같은 선지 목록(A·B·C)을 여러 증례에 돌려 쓰는 정태오식 + 진술형 몇 개.
# 근거: cg_jungtaeo_acls.md · q02_acls.py(강의록 쪽수·STT 시각) · 앱 기출 노트(sj-y-acls-*). vasopressin·atropine(심정지)은 오답 처리.
T = '티야'
L = '강의록 「ACLS」(정태오)'
S = 'STT 11/24 1–2교시(정태오)'
def SRC(topic, p, t):
    return '[R형 변형] 정태오 ' + topic + ' · 근거: ' + L + ' p.' + p + ((' · ' + S + ' 약 ' + t) if t else '')
M = '[모두 고르기] '

def card(no, stem, opts, ans, expl, reasons, src):
    assert len(opts) == len(reasons)
    exps = [('정답 – ' if (i + 1) in ans else '오답 – ') + r for i, r in enumerate(reasons)]
    return (T, 'rx-a-%02d' % no, M + stem, list(opts), sorted(ans), expl, exps, src, [])

# ── 공통 선지 A: 심정지(맥박 없음) – 2016 R38·2018 객35형
A = ['Chest compression', 'ECG monitoring', 'Oxygen supply', 'Defibrillation 100 J',
     'Epinephrine 1 mg IV', 'Atropine 1 mg IV', 'Magnesium 1–2 g IV', 'Amiodarone 300 mg IV',
     'Adenosine 6 mg IV', 'Synchronized cardioversion 100 J', 'Vasopressin 40 U IV',
     'Unsynchronized defibrillation 200 J']

# ── 공통 선지 B: 2019 주1·주2 공통보기형
B = ['기관내 삽관(advanced airway)', '압박자 교대 때마다 맥박 확인', 'Epinephrine 1 mg IV', 'Adenosine 6 mg IV',
     'Amiodarone 300 mg IV', 'Synchronized cardioversion 100 J', 'Unsynchronized cardioversion 200 J',
     'Magnesium 1–2 g IV', '수액·수혈로 원인(출혈) 교정', 'Atropine 1 mg IV', 'Sodium bicarbonate 일상(routine) 투여']

# ── 공통 선지 C: 맥박 있는 빈맥·서맥
C = ['Vagal maneuver', 'Adenosine 6 mg IV 급속 주입', 'Verapamil(CCB) IV', 'β-blocker IV', 'Procainamide IV',
     'Amiodarone 150 mg IV', 'Magnesium 1–2 g IV', 'Synchronized cardioversion', 'Unsynchronized defibrillation(고에너지)',
     'Atropine 1 mg IV', 'Transcutaneous pacing(TCP)', 'Dopamine 또는 epinephrine 지속 주입', '특별한 처치 없이 관찰']

Q = [
# ===== A 세트 =====
card(1, '60세 남자가 심정지로 내원했다. 초기 심전도는 심실세동(VF)이었고 즉시 CPR을 시작했다. 10분이 지난 지금도 리듬은 VF 그대로다. 지금 시점에 해당하는(할 수 있는) 것을 모두 고르시오.',
 A, [1, 2, 3, 5, 8, 12],
 'VF 지속 = shockable 쪽 심정지 알고리즘: shock → CPR 2분(IV) → shock → CPR + epinephrine 1 mg 3–5분마다 → shock → CPR + amiodarone 300 mg(다음 150 mg) 반복. 10분이면 이 전부가 해당 – 가슴압박·모니터·산소(알고리즘 첫 칸 「Start CPR, give oxygen, attach monitor/defibrillator」) + 비동기 200 J + epinephrine + amiodarone. 함정: 100 J(약함 – biphasic 120–200, 모르면 기계 최대치), atropine(심정지에서 빠짐), vasopressin(교수님 「지금은 거의 안 씁니다」), synchronized(VF는 QRS가 없어 동기화 불가), Mg(TdP일 때만), adenosine(SVT). 근거: 강의록 p.86–87 · STT 약 37:51–40:39.',
 ['압박은 처음부터 끝까지.', '2분마다 리듬 확인 – 모니터 계속.', '알고리즘 첫 칸 「Give oxygen」.', '에너지 부족 – biphasic 120–200 J, 모르면 최대치(14:32).',
  '2번째 shock 뒤부터 3–5분마다.', '심정지에서는 안 씀(서맥용).', 'TdP(QT 연장 다형성 VT)일 때만 추가.', '3번째 shock 뒤 300 mg, 다음 150 mg.',
  '안정 SVT용.', 'VF는 QRS가 없어 동기화 불가 – 비동기로.', '「지금은 거의 안 씁니다」(40:39) – epinephrine 사용.', 'VF → 비동기 제세동.'],
 SRC('VF 지속(10분)', '86–87', '37:51–40:39')),

card(2, '55세 남자가 목격된 상태에서 쓰러졌다. 패드를 붙이자 첫 리듬이 VF다. 아직 정맥로는 없다. 「첫 번째 shock과 그 직후 2분 CPR」 구간에 해당하는 것을 모두 고르시오.',
 A, [1, 2, 3, 12],
 '첫 리듬 VF → 바로 비동기 shock → 곧바로 CPR 2분(이때 IV/IO 확보). 약물은 아직 – epinephrine은 2번째 shock 뒤, amiodarone은 3번째 shock 뒤부터. 교수님: ACLS라도 가장 중요한 건 즉시 압박과 조기 제세동(02:07). 함정: 첫 구간부터 약을 고르는 것. 근거: 강의록 p.8·86–87 · STT 약 02:07, 37:51–38:44.',
 ['즉시 압박 – 가장 중요(02:07).', '리듬 확인에 필수.', '「Give oxygen」.', '120–200 J(biphasic)보다 약함.',
  '아직 아님 – 2번째 shock 뒤.', '심정지엔 안 씀.', 'TdP 아님.', '아직 아님 – 3번째 shock 뒤.',
  'SVT용.', 'VF는 동기화 불가.', '거의 안 씀.', '첫 리듬 VF → 즉시 비동기 shock.'],
 SRC('VF 시점별(첫 shock)', '8·86–87', '37:51–38:44')),

card(3, '(2번 증례 계속) 두 번째 리듬 확인에서도 VF라 두 번째 shock을 주었고 정맥로가 확보되었다. 다음 2분 CPR 동안 해당하는 것을 모두 고르시오.',
 A, [1, 2, 3, 5],
 '두 번째 shock 후 CPR 2분 + epinephrine 1 mg(3–5분마다), advanced airway 고려. amiodarone은 아직 – 세 번째 shock 뒤 300 mg. 함정: amiodarone을 epinephrine과 같은 시점에 고르는 것, shock을 2분 안에 또 고르는 것(리듬 확인은 2분 뒤). 근거: 강의록 p.86–87 · STT 약 37:51–38:44.',
 ['CPR 계속.', '모니터 계속.', '산소.', '약하고, 지금은 2분 CPR 구간.',
  '2번째 shock 뒤 첫 epinephrine.', '심정지엔 안 씀.', 'TdP 아님.', '아직 – 3번째 shock 뒤.',
  'SVT용.', 'VF는 동기화 불가.', '거의 안 씀.', '방금 shock – 다음 리듬 확인(2분 뒤)까지는 CPR.'],
 SRC('VF 시점별(2번째 shock 후)', '86–87', '37:51–38:44')),

card(4, '(2번 증례 계속) 세 번째 리듬 확인에서도 VF라 세 번째 shock을 주었다. 첫 epinephrine은 3분 전에 들어갔다. 다음 2분 CPR 동안 해당하는 것을 모두 고르시오.',
 A, [1, 2, 3, 5, 8],
 '세 번째 shock 뒤: CPR 2분 + amiodarone 300 mg(효과 없으면 다음 150 mg) + epinephrine은 3–5분 간격으로 계속. amiodarone은 VF를 없애는 약이 아니라 「디피브레이션 효과를 높여주기 위해」(39:39). 함정: vasopressin으로 epinephrine 대체(지금 거의 안 씀), atropine. 근거: 강의록 p.86–87·114 · STT 약 38:44–40:39.',
 ['CPR 계속.', '모니터 계속.', '산소.', '약하고, 지금은 2분 CPR 구간.',
  '3–5분마다 반복 – 3분 지났으니 해당.', '심정지엔 안 씀.', 'TdP 아님.', '3번째 shock 뒤 300 mg.',
  'SVT용.', 'VF는 동기화 불가.', '거의 안 씀(40:39).', '방금 shock – 2분 CPR 뒤 리듬 확인.'],
 SRC('VF 시점별(3번째 shock 후)', '86–87·114', '38:44–40:39')),

card(5, '60세 남자, VF로 심정지 후 CPR 10분째이며 리듬은 그대로다. 이 10분 동안 사용 가능한 「약물」만 모두 고르시오.',
 A, [5, 8],
 '2018 객35형. 약물만 고르면 epinephrine 1 mg(3–5분마다)과 amiodarone 300 mg(→150 mg) 두 개. 압박·모니터·산소·shock은 약물이 아니다. Mg는 TdP일 때만, atropine은 심정지에서 빠짐, vasopressin은 교수님이 「지금은 거의 안 씁니다」. 근거: 강의록 p.86–87 · STT 약 37:51–40:39.',
 ['약물 아님.', '약물 아님.', '약물로 묻는 게 아님(처치).', '약물 아님(에너지도 부족).',
  'VF 지속 – 약물 ①.', '심정지에선 안 씀.', 'TdP일 때만.', 'VF 지속 – 약물 ②.',
  'SVT용.', '약물 아님.', '거의 안 씀 – 이번엔 오답.', '약물 아님.'],
 SRC('VF 지속 약물', '86–87', '37:51–40:39')),

card(6, '42세 남자가 길에서 쓰러졌다. 반응·호흡·맥박이 없고 모니터에는 QRS 축이 꼬이듯 바뀌는 다형성 VT(torsades de pointes)가 보인다. 세 번의 shock 뒤에도 같은 리듬이다. 해당하는 것을 모두 고르시오.',
 A, [1, 2, 3, 5, 7, 8, 12],
 '맥박 없는 TdP = 무맥성 VT → VF와 똑같이(비동기 shock + CPR + epinephrine + 3번째 shock 뒤 amiodarone) 하되 마그네슘을 더한다(「치료는 똑같이 하되 마그네슘을 더한다」 56:33). Mg 1–2 g을 D5W에 희석. 함정: synchronized(다형성은 QRS를 못 맞춤), 100 J. 근거: 강의록 p.86–87·117 · STT 약 44:04–44:55, 56:33.',
 ['CPR.', '모니터.', '산소.', '에너지 부족.',
  '무맥 → epinephrine.', '심정지엔 안 씀.', 'TdP → Mg 1–2 g(D5W) 추가.', '3번 shock 뒤에도 지속 → amiodarone.',
  'SVT용.', '다형성 – 동기화 불가.', '거의 안 씀.', '무맥 다형성 VT → 비동기.'],
 SRC('무맥성 TdP', '86–87·117', '44:55·56:33')),

card(7, '70세 여자가 집에서 쓰러져 119가 CPR을 하며 왔다. 반응·호흡·맥박이 없고 모니터는 평평한 직선이다(lead를 바꿔도 fine VF 아님 – 무수축). 해당하는 것을 모두 고르시오.',
 A, [1, 2, 3, 5],
 '무수축(asystole)은 non-shockable → shock 없이 CPR 2분 + epinephrine 1 mg 3–5분마다 + 원인 찾기. 애매하면 lead를 바꿔 fine VF인지 확인(11:52). 함정: 「혹시 몰라」 shock, atropine(예전엔 무수축에 썼지만 지금은 빠짐), vasopressin, amiodarone(VF·pVT용). 근거: 강의록 p.22·75·86–87 · STT 약 11:52, 34:06.',
 ['CPR.', '리듬 확인 – lead도 바꿔 봄.', '산소.', '무수축은 shock 안 함.',
  '무수축 → epinephrine 1 mg 3–5분마다.', '심정지에서 빠짐.', 'TdP용.', 'VF·pVT용.',
  'SVT용.', 'shock 안 함.', '거의 안 씀.', '무수축은 shock 안 함.'],
 SRC('무수축', '22·75·86–87', '11:52·34:06')),

card(8, '58세 남자가 VF로 쓰러져 한 번의 제세동 뒤 2분 CPR을 하고 리듬을 보니 규칙적인 좁은 QRS(동리듬 80회)였고 경동맥 맥박이 뚜렷하며 혈압도 정상이다(ROSC). 지금 「이어서」 해당하는 것을 모두 고르시오.',
 A, [2, 3],
 '맥박이 돌아왔으니(ROSC) 더는 심정지 알고리즘이 아님 → 압박·shock·심정지 약물을 멈추고 모니터·산소를 유지하며 심정지 후 치료로 넘어간다. 교수님은 post-cardiac arrest care 세부(저체온 등)는 「학생이 굳이 알 필요는 없다」고 빼셨고, 체온은 TTM – 정상 체온 유지면 된다(01:12:06). 함정: 「VF였으니 amiodarone·epinephrine 계속」. 근거: 강의록 p.86–87·173 · STT 약 01:12:06–01:14:54.',
 ['맥박이 있으면 압박 중단.', '리듬 감시는 계속.', '산소 공급 유지.', '맥박 있는 동리듬 – shock 대상 아님.',
  '심정지 약 – 맥박 회복 후엔 아님.', '서맥 아님.', 'TdP 아님.', '심정지 VF 약 – 지금은 아님.',
  'SVT 아님.', '빈맥 아님.', '거의 안 씀.', '맥박 있음 – 제세동 금지.'],
 SRC('ROSC 직후', '86–87·173', '01:12:06–01:14:54')),

# ===== B 세트 =====
card(9, '65세 여자가 심정지 상태로 119 CPR을 받으며 왔다. 반응·호흡·경동맥 맥박이 없고 심전도는 VF가 지속된다. 시행할 수 있는 치료를 모두 고르시오.',
 B, [1, 3, 5, 7],
 '2019 주2형 공통보기. VF 지속 → 비동기 200 J + epinephrine + amiodarone(300 mg) + advanced airway. 함정: 교대 때마다 맥박 확인(압박 중단만 늘림 – CPR 중엔 2분마다 「리듬」 확인), synchronized, Mg(TdP), atropine, bicarbonate 일상 투여(권장 안 함). 근거: 강의록 p.86–87·104·119 · STT 약 37:51–39:39.',
 ['advanced airway 고려(epinephrine 무렵).', '중단만 늘림(p.104).', 'VF → epinephrine.', 'SVT용.',
  'VF → 3번째 shock 뒤 300 mg.', 'VF는 동기화 불가.', 'VF → 비동기 200 J.', 'TdP일 때만.',
  '출혈 증례 아님.', '심정지에서 빠짐.', 'routine 투여 안 함(p.119).'],
 SRC('VF 지속(공통보기)', '86–87·104·119', '37:51–39:39')),

card(10, '중년 남자가 길에서 쓰러졌다. 자극에 반응·자발호흡·목동맥 맥박이 없고 심전도는 무수축이 지속된다. 즉각 시행해야 하는 치료를 모두 고르시오.',
 B, [1, 3],
 '2019 주1형(같은 공통보기). 무수축 → shock 없이 CPR + epinephrine 1 mg + advanced airway. 함정: shock(⑥⑦), amiodarone(VF·pVT용), atropine(심정지에서 빠짐), 교대마다 맥박 확인. 근거: 강의록 p.86–87·104 · STT 약 34:06.',
 ['advanced airway.', '중단만 늘림.', '무수축 → epinephrine.', 'SVT용.',
  'VF·pVT용.', '무수축은 shock 안 함.', '무수축은 shock 안 함.', 'TdP용.',
  '출혈 단서 없음.', '심정지에서 빠짐.', 'routine 안 함.'],
 SRC('무수축(공통보기)', '86–87·104', '34:06')),

card(11, '30세 남자가 교통사고로 다량 출혈 뒤 응급실에서 심정지가 왔다. 모니터에는 좁은 QRS 리듬이 규칙적으로 나오지만 맥박이 만져지지 않는다. 해당하는 것을 모두 고르시오.',
 B, [1, 3, 9],
 '리듬은 있는데 맥박이 없음 = PEA. 교수님 예: 외상 hypovolemia – 「신호는 계속 나오는데 반응을 못 하는 것」(34:06) → shock 없이 CPR + epinephrine + 원인 교정(수혈·수액). 함정: 정상처럼 보이는 리듬에 adenosine·cardioversion, 교대마다 맥박 확인. 근거: 강의록 p.75·86–87 · STT 약 34:06.',
 ['advanced airway.', '중단만 늘림.', 'PEA → epinephrine.', 'SVT 아님 – 맥박 없음.',
  'VF·pVT용.', 'PEA는 shock 안 함.', 'PEA는 shock 안 함.', 'TdP 아님.',
  '원인(출혈) 교정 – PEA 치료의 핵심.', '심정지에서 빠짐.', 'routine 안 함.'],
 SRC('PEA(외상 출혈)', '75·86–87', '34:06')),

card(12, '48세 여자가 QT 연장 약을 먹다 쓰러졌다. 반응·맥박이 없고 리듬은 torsades de pointes이며 shock 세 번 뒤에도 지속된다. 해당하는 것을 모두 고르시오.',
 B, [1, 3, 5, 7, 8],
 '같은 공통보기, 리듬만 바꿈. 무맥 TdP = 무맥성 VT 치료(비동기 shock + epinephrine + amiodarone + airway) + Mg 1–2 g. 함정: synchronized(다형성은 동기화 불가). 근거: 강의록 p.86–87·117 · STT 약 44:55·56:33.',
 ['advanced airway.', '중단만 늘림.', '무맥 → epinephrine.', 'SVT용.',
  '3번 shock 뒤 지속 → amiodarone.', '다형성 – 동기화 불가.', '무맥 다형성 VT → 비동기.', 'TdP → Mg 추가.',
  '출혈 단서 없음.', '심정지에서 빠짐.', 'routine 안 함.'],
 SRC('무맥성 TdP(공통보기)', '86–87·117', '44:55·56:33')),

# ===== C 세트 =====
card(13, '55세 여자가 두근거림만 호소하며 왔다. 혈압·의식은 정상이고 흉통·호흡곤란은 없다. 심전도는 QRS가 좁고(1칸 정도) 규칙적인 빈맥 170회다. 지금 먼저 시행할 수 있는 것을 모두 고르시오.',
 C, [1, 2],
 '교수님 수업 증례(01:01:19): stable + narrow(3칸 미만) + regular → SVT → vagal maneuver, 안 되면 adenosine 6 → 12 mg. 함정: 처음부터 CCB·β차단제(재발 때), cardioversion(불안정일 때). 근거: 강의록 p.130·145 · STT 약 51:45–53:42, 01:02:18.',
 ['SVT 1단계.', 'vagal 실패 시 6 → 12 mg.', '전환 후 재발 때 고려 – 지금은 아님.', '재발 때 고려 – 지금은 아님.', 'WPW+AF용.',
  'VT용.', 'TdP용.', '안정 – 전기치료 불필요.', '맥박 있는 SVT – 금기.',
  '서맥용.', '서맥용.', '서맥용.', '170회 빈맥 – 처치 필요.'],
 SRC('안정 narrow regular(SVT)', '130·145', '01:02:18')),

card(14, '(13번 증례 계속) adenosine으로 동리듬이 되었다가 30분 뒤 같은 SVT가 다시 왔다. 여전히 안정적이다. 할 수 있는 것을 모두 고르시오.',
 C, [2, 3, 4],
 '전환됐다가 다시 오면 adenosine 재시도 또는 CCB·β차단제(요즘은 β차단제 루틴)(52:42). 함정: procainamide(WPW+AF), cardioversion(안정). 근거: 강의록 p.130·145 · STT 약 52:42–53:42.',
 ['이미 해 봄 – 재발엔 약물.', '재발 → 다시 시도 가능.', '재발 → CCB.', '재발 → β차단제(요즘 루틴).', 'WPW+AF용.',
  'VT용.', 'TdP용.', '안정 – 불필요.', '금기.',
  '서맥용.', '서맥용.', '서맥용.', '재발 – 처치 필요.'],
 SRC('SVT 재발', '130·145', '52:42–53:42')),

card(15, '68세 남자가 하루 전부터 두근거린다. 혈압·의식 정상, 흉통 없음. 심전도는 좁은 QRS가 불규칙한 심방세동 130회다(WPW 소견 없음). 지금 할 수 있는 것을 모두 고르시오.',
 C, [3, 4],
 '안정 narrow irregular(AF·flutter) → rhythm이 아니라 rate control(CCB·β차단제). 갑자기 리듬을 바꾸면 심방 혈전이 튈 수 있어 48시간 이상이면 항응고 후 전환. 불안정해야 cardioversion. 함정: adenosine(SVT용), vagal. 근거: 강의록 p.149 · STT 약 53:42, 01:09:18–01:10:13.',
 ['SVT용.', 'SVT용 – AF는 전환 안 됨.', 'rate control.', 'rate control.', 'WPW+AF일 때.',
  'VT용.', 'TdP용.', '안정 – rate control 먼저.', '금기.',
  '서맥용.', '서맥용.', '서맥용.', '130회 – rate control 필요.'],
 SRC('안정 AF(narrow irregular)', '149', '53:42·01:09:18')),

card(16, '62세 남자가 두근거림으로 왔다. 혈압·의식 정상이고 흉통은 없다. 심전도는 QRS 0.16초의 규칙적·단형 빈맥으로 VT가 확실하다. 좌심실 구혈률은 50%다. 할 수 있는 것을 모두 고르시오.',
 C, [5, 6, 8],
 '안정 wide regular = VT → amiodarone 150 mg 또는 (elective) synchronized cardioversion 100 J. procainamide도 monomorphic VT에 쓸 수 있는데 좌심실 기능이 30% 이상 남았을 때 효과(01:11:09). 함정: 애매할 때만 adenosine(VT 확실), 비동기(맥박 있음). 근거: 강의록 p.137·143·170 · STT 약 54:38–55:44, 58:28, 01:11:09.',
 ['SVT용.', 'VT인지 애매할 때만 시도 – 이 증례는 확실한 VT.', 'wide 빈맥엔 안 씀.', '이 증례 선택지 아님.', 'LV 기능 보존 monomorphic VT에 가능.',
  '안정 VT → 150 mg.', 'TdP용.', 'wide regular 100 J.', '맥박 있음 – 비동기 아님.',
  '서맥용.', '서맥용.', '서맥용.', 'VT – 처치 필요.'],
 SRC('안정 wide regular(VT)', '137·143·170', '54:38·01:11:09')),

card(17, '80세 남자가 두근거림으로 왔다. 심전도는 QRS가 넓고 매우 불규칙하며, 이전 심전도에 PR이 짧고 delta wave가 있었다(WPW + 심방세동). 상황(안정/불안정)에 따라 쓸 수 있는 것을 모두 고르시오.',
 C, [5, 8],
 'WPW + AF에 AV node 차단제(adenosine·CCB·β차단제)를 쓰면 VF가 생긴다 – 「절대 써서는 안 돼요 … 프로케나마이드만」(56:33). 불안정하면 synchronized cardioversion. amiodarone은 문제는 없지만 요즘 권장 안 함. 근거: 강의록 p.149·171 · STT 약 56:33, 01:05:29.',
 ['효과 없음 – 약물 선택지 아님.', 'AV node 차단 – VF 위험.', 'AV node 차단 – 금기.', 'AV node 차단 – 금기(주의).', '안정 WPW+AF의 약.',
  '요즘 권장 안 함.', 'TdP용.', '불안정하면 동기화 전환.', '맥박 있음 – 비동기 아님.',
  '서맥용.', '서맥용.', '서맥용.', '빠른 pre-excited AF – 위험.'],
 SRC('WPW+AF', '149·171', '56:33·01:05:29')),

card(18, '50세 여자가 어지럼으로 왔다. 혈압 70/40, 의식이 흐려지고 있고 맥박은 약하게 만져진다. 모니터는 QT 연장 뒤 생긴 torsades de pointes다. 해당하는 것을 모두 고르시오.',
 C, [7, 9],
 '불안정 다형성 VT(TdP)는 QRS를 맞출 수 없어 synchronized가 아니라 고에너지 unsynchronized(강의록 p.143) + hypomagnesemia와 관계된 경우가 많아 Mg 1–2 g(44:55). 함정: 「맥박 있으니 synchronized」, amiodarone 150(단형 VT용), procainamide(QT 연장이면 피함). 근거: 강의록 p.117·137·143 · STT 약 44:55, 59:27–01:00:15.',
 ['효과 없음.', '다형성 VT엔 안 씀.', '금기.', '이 증례 아님.', 'QT 연장이면 피함(p.137).',
  '단형 VT용.', 'TdP → Mg.', '다형성 – QRS 못 맞춤.', '불안정 다형성 VT → 고에너지 비동기.',
  '서맥용.', '서맥용.', '서맥용.', '불안정 – 즉시 처치.'],
 SRC('불안정 TdP(맥박 있음)', '117·143', '44:55·01:00:15')),

card(19, '74세 여자가 어지럼·실신감으로 왔다. 심박수 36회, 혈압 75/40, 식은땀이 난다. 할 수 있는 것을 모두 고르시오.',
 C, [10, 11, 12],
 '증상(저혈압·쇼크 징후) 있는 서맥 → atropine 1 mg(강의록 0.5 mg을 교수님이 1 mg으로 정정), 3–5분마다 최대 3 mg → 효과 없으면 dopamine(2–20 μg/kg/min) 또는 epinephrine(2–10 μg/min) 지속 주입 + 경피적 pacing. 함정: 빈맥 약, 관찰(증상 있음). 근거: 강의록 p.121·126 · STT 약 47:43–49:36.',
 ['빈맥용.', '빈맥용.', '빈맥용.', '서맥 악화.', '빈맥용.',
  '빈맥용.', 'TdP용.', '빈맥용.', '맥박 있음 – 금기.',
  '1 mg, 최대 3 mg.', 'atropine 무효 시.', 'atropine 무효 시.', '증상 있음 – 처치 필요.'],
 SRC('증상 서맥', '121·126', '47:43–49:36')),

card(20, '60세 남자가 VF로 한 번 제세동 뒤 ROSC가 되었다. 맥박은 만져지나 심박수 34회, 혈압 70/40이다. atropine을 1 mg씩 세 번(총 3 mg) 주었지만 변화가 없다. 다음으로 할 수 있는 것을 모두 고르시오.',
 C, [11, 12],
 'ROSC 뒤 맥박이 있으면 심정지가 아니라 「맥박 있는 서맥」 알고리즘(2023 객 – 정답 pacing). atropine 최대 3 mg까지 효과 없으면 dopamine·epinephrine 지속 주입 + TCP(HR 60, 120 mA에서 capture 후 10씩 낮춤). transvenous pacing은 요즘 거의 안 씀. 함정: 다시 제세동, atropine 추가. 근거: 강의록 p.121·123·126 · STT 약 47:43–49:36.',
 ['빈맥용.', '빈맥용.', '빈맥용.', '서맥 악화.', '빈맥용.',
  '빈맥용.', 'TdP용.', '빈맥용.', '맥박 있는 서맥 – 금기.',
  '이미 최대 3 mg.', 'atropine 무효 → TCP.', 'atropine 무효 → 지속 주입.', '저혈압 – 처치 필요.'],
 SRC('ROSC 후 서맥', '121·123·126', '47:43–49:36')),

# ===== 진술형 =====
(T, 'rx-a-21', M + '빈맥 환자에게서 「unstable」로 판단해 즉시 synchronized cardioversion을 해야 하는 소견을 모두 고르시오.',
 ['저혈압', '급성 의식 변화', '쇼크 징후', '허혈성 흉통', '급성 심부전', '두근거림만 있음', '심박수 150회 이상(다른 증상 없음)', 'QRS 0.12초 이상', 'RR 간격 불규칙'],
 [1, 2, 3, 4, 5],
 '강의록 p.129: hypotension, acutely altered mental status, signs of shock, ischemic chest discomfort, acute heart failure → 「바로 … 싱크로나이즈드 카디오버전」(51:45). QRS 폭·규칙성은 stable일 때 약물을 고르는 기준이지 불안정 기준이 아니다. 교수님 증례: 두근거림만 → stable(01:02:18), 흉통 → unstable(01:03:18). 근거: 강의록 p.129·137 · STT 약 50:33–51:45, 01:02:18–01:03:18.',
 ['정답 – unstable 5징후.', '정답 – unstable 5징후.', '정답 – unstable 5징후.', '정답 – 72세 흉통 증례 = unstable.', '정답 – unstable 5징후.',
  '오답 – 두근거림만은 stable(55세 증례).', '오답 – 빠르기만으로는 불안정 아님.', '오답 – wide/narrow 구분 기준일 뿐.', '오답 – regular/irregular 구분 기준일 뿐.'],
 SRC('불안정 빈맥 판정', '129·137', '50:33–51:45'), []),

(T, 'rx-a-22', M + '제세동(unsynchronized)과 동기화 심율동전환(synchronized cardioversion)에 대한 설명으로 옳은 것을 모두 고르시오.',
 ['VF·무맥성 VT는 unsynchronized로 쏜다', 'VF는 QRS가 bizarre해 기계가 동기화할 수 없다', '재분극(T파) 중에 전기가 들어가면 VF가 생길 수 있어 QRS에 맞춘다',
  '저에너지 unsynchronized shock은 VF를 유발하기 쉽다', '좁고 규칙적인 빈맥의 초기 동기화 에너지는 50–100 J이다', '넓고 규칙적인 단형 VT의 초기 동기화 에너지는 100 J이다',
  '불안정 다형성 VT는 synchronized 100 J로 시작한다', 'AED는 synchronized shock도 줄 수 있다', '제세동 에너지를 모르겠으면 가장 낮은 값부터 시작한다',
  '좁고 불규칙한 빈맥(AF)의 초기 동기화 에너지는 50 J 이하로 충분하다'],
 [1, 2, 3, 4, 5, 6],
 '교수님(58:28–01:01:19): 동기화는 QRS에 딱 맞춰 넣어 T파 쪽 자극으로 생기는 VF를 피하는 것, VF는 QRS가 bizarre해 인지 못 해 비동기로 큰 에너지. 에너지: narrow regular 50–100, narrow irregular 100–200(강의록 120–200), wide regular 100. 불안정 다형성 VT는 고에너지 unsynchronized(p.143). AED는 synchronized 못 줌(p.28). 「잘 모르겠으면 무조건 큰 걸 써라」(14:32). 근거: 강의록 p.28·139·141·143 · STT 약 14:32, 58:28–01:01:19.',
 ['정답 – 맥박 없음 → 제세동.', '정답 – 동기화 불가(01:00:15).', '정답 – 동기화의 이유.', '정답 – p.141 「likely to induce VF」.', '정답 – 50–100 J.', '정답 – 100 J.',
  '오답 – 고에너지 unsynchronized(p.143).', '오답 – AED는 synchronized 못 줌(p.28).', '오답 – 모르면 기계 최대치.', '오답 – 120–200 J(교수님 100–200).'],
 SRC('제세동 vs 동기화', '28·139·141·143', '58:28–01:01:19'), []),

(T, 'rx-a-23', M + '교수님이 설명한 성인 high-quality CPR 요소로 옳은 것을 모두 고르시오.',
 ['압박 속도 분당 100–120회', '압박 깊이 5–6 cm', '압박 후 완전한 이완(complete recoil)', '압박 중단 최소화', '과환기 피하기',
  '의료진은 전문기도 전 30:2', '전문기도 삽관 후엔 압박을 멈추지 않고 6초마다 1회 환기', '압박자 교대 때마다 맥박 확인', '분당 120회 이상으로 빠를수록 좋다',
  '흉곽 두께의 1/2 깊이', '압박 시간 70% : 이완 30%'],
 [1, 2, 3, 4, 5, 6, 7],
 '강의록 p.10–11(Chest Compressions 5항목) · STT 04:54: 100–120회, 5–6 cm, complete recoil, 중단 최소화, 과환기 피하기. 이완기에 관상동맥이 관류되므로 누르는 것만큼 recoil도 중요 – 50:50(05:53). 「여러분들은 의료진이기 때문에 30대2로 무조건」(08:58). 전문기도 후 6초마다 1회(p.108). 과환기는 흉강내압↑·CPP↓(03:03 「특히 문제」). 근거: 강의록 p.10–17·104·108 · STT 약 03:03–08:58.',
 ['정답.', '정답.', '정답 – 50:50.', '정답 – 멈추면 CPP↓.', '정답 – 「특히 문제」(03:03).', '정답 – 08:58.', '정답 – p.108.',
  '오답 – 중단만 늘림(p.104).', '오답 – 120회 넘게는 권장 안 함.', '오답 – 성인은 5–6 cm.', '오답 – 50:50.'],
 SRC('high-quality CPR', '10–17·108', '03:03–08:58'), []),

(T, 'rx-a-24', M + '심정지 환자를 기관내 삽관했다. 튜브 위치 확인·관리로 옳은 것을 모두 고르시오.',
 ['ETCO2(색깔 변화 또는 수치)가 지속적으로 나오는지 본다', '가슴이 양쪽으로 부풀고 폐음이 들리는지 확인한다', 'esophageal bulb를 눌러 원상복귀되는지 본다',
  '남자 21–23 cm, 여자 20–22 cm(앞니 기준) 깊이를 확인한다', 'CPR 중 ETCO2가 10 mmHg 미만이면 압박의 질을 높인다', '정상 ETCO2는 35–45 mmHg이다',
  '흉부 X선이 나올 때까지 환기를 중단한다', '산소포화도가 100%가 될 때까지 기다려 확인한다', '동맥혈가스로 먼저 위치를 확인한다', '튜브를 2 cm 더 밀어 넣어 본다'],
 [1, 2, 3, 4, 5, 6],
 '교수님(31:23): CO2가 잘 나오는지 – 색깔로, 수치로. 식도 삽관이면 bulb가 원상복귀 안 됨. 강의록 p.71 「Chest expansion & listening lung」, p.61 깊이(남 21–23, 여 20–22, 끝은 carina 위 2–3 cm), p.71–72 ETCO2 정상 35–45, CPR 중 낮으면(10 미만) 압박 질 개선. 함정: 확인을 핑계로 환기·압박 중단. 근거: 강의록 p.61·71–72 · STT 약 27:42, 31:23.',
 ['정답 – 가장 먼저(31:23).', '정답 – p.71.', '정답 – 식도면 복귀 안 됨.', '정답 – p.61.', '정답 – 낮은 ETCO2 = 압박 질 문제.', '정답 – p.71–72.',
  '오답 – 환기 중단은 위험.', '오답 – 시간 낭비, 위치 확인법 아님.', '오답 – 위치 확인법 아님.', '오답 – 근거 없음(기관지 삽관 위험).'],
 SRC('기관삽관 확인·ETCO2', '61·71–72', '27:42·31:23'), []),

(T, 'rx-a-25', M + '강의록·교수님 설명에 맞는 약물 용량을 모두 고르시오.',
 ['심정지 epinephrine 1 mg IV, 3–5분마다', 'VF amiodarone 1차 300 mg, 2차 150 mg', '안정 VT amiodarone 150 mg', '증상 서맥 atropine 1 mg, 3–5분마다 최대 3 mg',
  'TdP magnesium 1–2 g(D5W 희석)', 'SVT adenosine 6 mg → 12 mg 급속 주입', '서맥 dopamine 2–20 μg/kg/min', '심정지 vasopressin 40 U로 epinephrine 대체',
  '증상 서맥 atropine 0.5 mg 최대 3 mg', '심정지(무수축) atropine 1 mg', 'VF amiodarone 1차 150 mg', 'adenosine 3 mg부터 시작'],
 [1, 2, 3, 4, 5, 6, 7],
 '심정지: epinephrine 1 mg 3–5분마다, amiodarone 300 → 150 mg(p.86–87). 안정 VT amiodarone 150 mg(p.137). 서맥 atropine – 교수님이 강의록 0.5 mg을 「1 mg을 주는 거예요」로 정정, 최대 3 mg(47:43). dopamine 2–20 μg/kg/min(p.126). Mg 1–2 g in D5W(p.117). adenosine 6 → 12(강의록 6–12–12). vasopressin은 「지금은 거의 안 씁니다」(40:39), atropine은 심정지에서 빠짐. 근거: 강의록 p.86–87·117·126·137·145 · STT 약 38:44, 40:39, 47:43, 52:42.',
 ['정답.', '정답.', '정답.', '정답 – 교수님 정정 용량.', '정답.', '정답.', '정답.',
  '오답 – 지금은 거의 안 씀.', '오답 – 0.5가 아니라 1 mg(정정).', '오답 – 심정지에서 빠짐.', '오답 – 1차는 300 mg.', '오답 – 6 mg부터.'],
 SRC('ACLS 약물 용량', '86–87·117·126·145', '38:44·47:43'), []),

(T, 'rx-a-26', M + '정맥로·골내로가 아직 없고 기관내 삽관만 된 심정지 환자다. 기관내관(endotracheal)으로 줄 수 있는 약을 모두 고르시오.',
 ['Lidocaine', 'Epinephrine', 'Atropine', 'Naloxone', 'Amiodarone', 'Adenosine', 'Sodium bicarbonate', 'Magnesium', 'Dopamine'],
 [1, 2, 3, 4],
 'LEAN(Lidocaine·Epinephrine·Atropine·Naloxone)은 폐에서 흡수 → IV 용량의 2–2.5배를 5–10 mL(DW·NS)에 희석해 준다(1 mL만 넣으면 관 벽만 적심). 그래도 IV/IO가 우선(2025: 가능하면 IV). 강의록 p.77엔 vasopressin도 있지만 지금은 거의 안 써 선지에서 뺌. 근거: 강의록 p.77 · STT 약 34:59–35:59, 37:51.',
 ['정답 – L.', '정답 – E.', '정답 – A.', '정답 – N.', '오답 – 기관내 투여 목록 아님.', '오답 – 기관내 투여 목록 아님.',
  '오답 – 기관내 투여 목록 아님.', '오답 – 기관내 투여 목록 아님.', '오답 – 기관내 투여 목록 아님.'],
 SRC('기관내 투여 약물', '77', '35:59'), []),
]

# 정태오 원본은 개수 명시형(2014·2019 「(2가지)」)과 무개수형(2016·2018 「모두 고르시오」)이 섞임 → 짝수 번호 카드는 개수 명시형으로.
def _count(c):
    n = len(c[4])
    stem = c[2].replace(M, '[%d가지 고르기] ' % n, 1).replace('모두 고르시오', '고르시오') + ' (%d가지)' % n
    return c[:2] + (stem,) + c[3:]
Q = [_count(c) if int(c[1][-2:]) % 2 == 0 else c for c in Q]

TQ = {'q02_acls': Q}
