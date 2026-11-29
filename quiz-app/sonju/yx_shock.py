# 야마 선지별 해설 · 저혈압과 쇼크(y_shock) – 태그 c=🎓올해 수업(정태오 11/25 5교시·신현백 11/25 3–4교시 강의록·STT) / w=📚학습지에만 / k=🧠수업 외 지식
# 선지 글자에 들어 있는 낱말로 해설을 고른다(묶음별 규칙, 위에서부터 처음 맞는 것). 카드 = 같은 문제로 합쳐진 카드의 첫 해·번호.
import y_shock
JT='정태오'; SH='신현백'
R = {
'fluidcl':[('알부민',f'틀림 – 알부민은 교질액, 사망률 이득 없음({JT} 「콜로이드 제제는 더 이상 필요 없다」)','c'),('스타치',f'틀림 – starch는 교질액(이득 없음, {JT})','c'),('colloid',f'틀림 – 교질액은 이득 없음({JT})','c'),
  ('normal saline +','틀림 – 문제의 원인이 생리식염수 자체','c'),('혈장',f'틀림 – 혈장제제는 소생 수액이 아님(교질액 이득 없음, {JT})','c'),('5dw','틀림 – 5% 포도당은 저장성, 소생 수액 아님','k'),('덱스트로스','틀림 – 5% 포도당은 저장성, 소생 수액 아님','k'),
  ('링거','맞음 – LR·Plasmalyte = balanced crystalloid(강의록 p.17 「수액 재소생 전략」, '+JT+' 약 18:24)','c'),('plasmalyte','맞음 – LR·Plasmalyte = balanced crystalloid('+JT+')','c')],
'plr10':[('10%','정답 – 강의록 p.17–18 PLR: SV/CO > 10% 증가면 수액 반응성 양성('+JT+' 약 13:55; '+SH+' 강의록 p.36은 BP 10–15% 상승)','c'),('%','틀림 – 기준은 10%','c')],
'plr':[('passive','맞음 – PLR(+)이면 수액 소생 indicate('+JT+' 약 13:55)','c'),('hyperlac','틀림 – NS가 일으키는 건 hyperchloremic metabolic acidosis, 피하려면 LR·Plasmalyte('+JT+')','c'),
  ('colloid','틀림 – 교질액은 이득 없음('+JT+')','c'),('혈관수축제','틀림 – 혈관이 「full」일 때 승압제가 가장 효과적 → 수액 먼저','c'),('10',f'틀림 – 강의록: 500–1000 mL를 5–20분에(초기 총 30 mL/kg)','c'),('20','틀림 – 강의록: 500–1000 mL를 5–20분에, 초기 총 30 mL/kg('+JT+')','c')],
'type':[('혈복강','저혈량성 – preload↓ SVR↑ CO↓','c'),('출혈','저혈량성 – preload↓ SVR↑','c'),('bleeding','저혈량성 – preload↓ SVR↑','c'),('화상','저혈량성 – preload↓ SVR↑','c'),('burn','저혈량성 – preload↓ SVR↑','c'),
  ('심근경색','심장성 – preload↑ SVR↑ CO↓','c'),('heart failure','심장성 – preload↑','c'),('척수','척수쇼크(spinal shock)는 척수 반사 소실로 신경성 쇼크와 다른 개념('+JT+' 약 54:34) – 학습지는 분배성 오답으로 처리','c'),
  ('긴장성','폐쇄성 – preload↓ SVR↑','c'),('폐색전','폐쇄성 – preload↓ SVR↑','c'),('pulmonary','폐쇄성 – preload↓ SVR↑','c'),
  ('패혈','분배성 – preload↓ SVR↓ CO 증가/혼합','c'),('폐혈','분배성 – preload↓ SVR↓ CO 증가/혼합','c'),('septic','분배성 – preload↓ SVR↓ CO 증가/혼합','c'),('아나필락시스','분배성 – preload↓ SVR↓','c'),
  ('hypovolemic','preload↓ SVR↑','c'),('cardiogenic','preload↑ SVR↑','c'),('obstructive','preload↓ SVR↑','c'),('distributive','preload↓ SVR↓ CO 증가/혼합 – 정답','c'),('cryptogenic','쇼크 분류에 없음','k')],
'anaph':[('국소','국소 두드러기 → 전신 아나필락시스 진행 「할 수 있다」가 맞음','c'),('노출','증상은 대개 노출 후 「60분 이내」(10분·즉시 아님)','c'),('재발','재발률은 원인별 10–60%, biphasic 최대 20% – 「거의 모든」 아님','c'),
  ('후두','맞음 – hoarseness는 생명을 위협하는 후두부종의 신호','c'),('hoarseness','hoarseness·호흡곤란은 혀가 아니라 「후두」 부종','c'),('호흡곤란','호흡곤란은 혀가 아니라 후두 부종','c'),('빠를','빠를수록 「중증」','c')],
'h1':[('lactate의','맞음 – lactate 측정, >2 mmol/L면 재측정(Hour-1)','c'),('스테로이드','Hour-1 bundle 항목 아님(불응성 쇼크 스테로이드는 논란) – 옳지 않은 선지','w'),('배양균','틀림 – 배양은 항생제 전에 채취하지만 결과를 기다리지 않고 즉시 광범위 항생제('+JT+' 약 46:50 「1시간 이내」)','c'),
  ('broad','맞음 – 광범위 항생제(1시간 이내, '+JT+')','c'),('혈관수축제','맞음 – 수액 중·후 저혈압이면 승압제로 MAP ≥65','c'),('30','맞음 – 저혈압 또는 lactate ≥4면 결정질액 30 mL/kg','c')],
'ptx':[('needle','정답 – 긴장성 기흉은 검사 없이 바늘 감압(2nd ICS MCL, '+JT+' 약 59:16)','c'),('흉강','바늘 감압 뒤 시행(결국 chest tube)','c'),('closed','바늘 감압 뒤 시행','c'),('pericardio','심낭압전의 치료','c'),('심낭','심낭압전의 치료','c'),
  ('intubation','양압 환기로 긴장성 기흉·저혈압 악화','c'),('삽관','양압 환기로 악화','c'),('fluid','원인(긴장성 기흉)을 먼저 해결','c'),('수액','원인(긴장성 기흉)을 먼저 해결','c')],
'ne':[('노르','정답 – 수액 후에도 저혈압 → 1차 승압제 norepinephrine('+JT+' 「퍼스트 초이스는 노르에피네프린」)','c'),('norepi','정답 – 1차 승압제 norepinephrine('+JT+')','c'),
  ('도파민','dopamine은 부정맥·사망률 증가로 사용 강하게 자제('+JT+')','c'),('dopamine','dopamine은 사용 강하게 자제('+JT+')','c'),('도부타민','dobutamine은 강심제 – 혈관 확장으로 혈압 더 떨어질 수 있음','c'),('dobutamine','dobutamine은 강심제 – 혈관 확장 작용','c'),
  ('아트로핀','빈맥 환자 – atropine은 서맥에 씀','c'),('atropine','빈맥 환자 – atropine은 서맥에 씀','c'),('트로글리','질산염은 혈압을 더 떨어뜨림','c'),('nitro','질산염은 혈압을 더 떨어뜨림','c')],
'rvmi':[('수액','정답 – RV infarct: volume loading, 질산염·이뇨제 피함(강의록 p.39 Treatment of Cardiogenic Shock)','c'),('도파민','승압제보다 수액 먼저(RV 경색은 preload 의존), dopamine은 자제','c'),('아트로핀','서맥이 있어도 우선은 수액(RV 경색·저혈압)','k'),
  ('베타','저혈압 쇼크에서 금기','c'),('나이트로','RV 경색에서 질산염은 저혈압 악화(avoid nitrates)','c')],
'auto':[('혈관수축 -','맞음 – 혈관 수축(Anrep)·HR 증가(Bowditch)·수축력 증가','c'),('혈관 수축 - 심박수 증가','맞음 – 혈관 수축·HR 증가·수축력 증가','c'),('혈관 수축, 심박수 증가','맞음 – 혈관 수축·HR 증가·수축력 증가','c'),('빈 호흡','쇼크에서 빈호흡은 생기지만 교감·RAAS 반응 목록(혈관수축·HR·수축력)에 없음 – 학습지 정답 아님','w'),('혈관 확장','틀림 – 혈관 「수축」','c'),('심박수 감소','틀림 – 심박수 「증가」(Bowditch)','c'),('소변 배출 증가','틀림 – RAAS로 수분 보존 → 소변 감소','c'),
  ('심근 수축력 증가','맞음 – 심근 수축력(CO) 증가','c'),('소변','틀림 – 소변은 감소','c')],
'qsofa':[('22회 이상 - 의식','맞음 – qSOFA: RR ≥22, 의식변화, SBP ≤100 중 2개('+JT+' 약 44:51, '+SH+' p.16)','c'),('22회 이상–의식','맞음 – qSOFA: RR ≥22, 의식변화, SBP ≤100 중 2개','c'),('30회','틀림 – 호흡수 기준은 22회','c'),('80mmhg','틀림 – 수축기혈압 기준은 100 이하','c')],
'ssc17':[('수혈','틀림 – Hb 7.0 이하(정태오 강의록 Hb ≥7–9 유지)','c'),('map 60','틀림 – MAP 65','c'),('6시간','틀림 – 첫 3시간 내 30 mL/kg(정태오 강의록 p.58 Hour-1 bundle은 저혈압·lactate ≥4면 1시간 안에 30 mL/kg)','w'),('에피네프린','틀림 – norepinephrine 우선(epinephrine은 NE 실패 시 2차, '+JT+')','c'),('배양균','틀림 – 배양 결과 기다리지 않고 광범위 항생제','c')],
'egdt':[('cap-map-sv02','EGDT 목표 CVP(「CAP」은 복원 오타 추정)·MAP ≥65·ScvO2 ≥70%('+JT+' 약 25:52: 중심정맥 10 이상, 산소포화도 70 이상)','c'),('sbp','목표는 수축기가 아닌 MAP','c'),('pc02','PCO2는 EGDT 목표 아님','k'),('hb','Hb는 목표 3요소 아님','k'),('po2','PO2는 목표 아님','k')],
'ssc12':[('저용량 dopamine','학습지 정답(복원자 해리슨 인용) – 올해 강의록은 dopamine 「사용 강하게 자제」, 신보호 목적 저용량 dopamine 근거 없음','c'),('norepinephrine과 dopamine','옛 SSC(2012)식 표현 – 올해는 NE 1차, dopamine 자제','c'),('vasopressin이','틀림 – vasopressin은 NE에 추가하는 2차 병용약','c'),('6l','틀림 – MAP 목표 미달이면 바로 승압제(수액은 30 mL/kg)','c'),('epinephrine이','틀림 – epinephrine은 lactate를 올림, 아나필락시스 1차·NE 실패 시 2차','c')],
'hypo':[('hypovolemic','정답 – 외상·복부팽만·저혈압·빈맥·Hb 저하·젖산 산증 → 출혈(저혈량성)','c'),('neurogenic','신경성은 서맥·따뜻한 사지, 척수손상 소견','c'),('cardiogenic','외상 복부팽만 – 심장 원인 단서 없음','c'),('early','패혈성(초기)은 발열·따뜻한 피부','c'),('late','감염 단서 없음','c')],
'cvp':[('외경','외경정맥 – 부작용 거의 없음, 진입 어려움(성공률 낮음), 유지 어렵고 불편','w'),('내경','내경정맥 – 성공률 높음, 유지 어렵고 불편('+SH+' STT: 기흉은 오히려 적고 초음파로 잘 보임)','c'),('쇄골','쇄골하정맥 – 가장 널리 이용, 유지 쉽고 편함, 기흉·지혈 곤란('+SH+' 약 49:53)','c'),
  ('대퇴','대퇴정맥 – 긴 도관, 유지 어렵고 불편, 감염·혈전 위험','w'),('액와','중심정맥압 측정에 흔히 쓰지 않음','k'),('슬와','중심정맥압 측정에 쓰지 않음','k')],
'drunk':[('소변량','음주 시 vasopressin 억제로 소변량 믿을 수 없음','w'),('혈압','정답 – 음주 상태에선 BP가 가장 도움','w'),('피부','음주로 혈관 확장 – 피부소견 믿을 수 없음','w'),('맥박','쇼크 정도를 제대로 반영 못함','w'),('호흡','특이적 지표 아님','w')],
'ag':[('','AG = Na − Cl − HCO3(K 제외)','w')],
'first':[('창백','정답 – skin signs가 가장 예민·빠르게 출현(adrenergic discharge, 출혈 후 1분 이내)','w'),('소변','두 번째로 빠른 소견','w'),('저혈압','late sign – '+SH+': 「저혈압이면 이미 대량출혈」(p.7)','c'),('의식','신경학적 징후는 마지막','w'),('호흡수','빠르고 깊은 호흡 → 나중에 느려짐(빠른 지표 아님)','w')],
'comp':[('adrenergic','정답 – adrenergic discharge가 가장 빠름(출혈 후 1분 이내)','w'),('angiote','vasoactive hormone – adrenergic 다음','w'),('interst','늦은 보상(간질액 재흡수)','w'),('intracellular','늦은 보상(세포내액 이동)','w'),('transcapillary','늦은 보상','w')],
'redis':[('심장','정답 – 뇌·관상순환은 유지('+JT+' 약 01:46)','c'),('뇌','정답 – 뇌·관상순환은 거의 수축 안 됨('+JT+' 약 01:46: 뇌·심장 관류를 무조건 먼저 지킴)','c'),('대장','장관 – 심하게 수축','w'),('피부','가장 심하게 수축','w'),('간','내장(splanchnic) – 심하게 수축','w'),('신장','심하게 수축','w'),('장','장관 관류 장애 심함 → MODS','w'),('대장','장관 – 심하게 수축','w'),('근골격','심하게 수축','w'),
  ('뇌','정답 – 뇌·관상순환은 거의 수축 안 됨('+JT+' 약 01:46: 뇌·심장 관류를 무조건 먼저 지킴)','c'),('심장','정답 – 뇌·관상순환은 유지('+JT+' 약 01:46)','c')],
'gut':[('gut','정답 – Gut: central organ in pathophysiology of shock(translocation·재관류 손상 → MODS)','w'),('장(','정답 – Gut: central organ in pathophysiology of shock','w'),('','강의록 문장은 「Gut이 central organ」','w')],
'fluidhv':[('하트만','정답 – 하트만 = lactated Ringer’s(balanced crystalloid)','c'),('링거','정답 – lactated Ringer’s(balanced crystalloid, '+JT+')','c'),("ringer",'정답 – lactated Ringer’s','c'),('알부민','교질액 – 이득 없음('+JT+')','c'),('colloid','교질액 – 논란/이득 없음','c'),
  ('적혈구','초기 치료는 결정질액, 혈액제제는 피함(학습지) – 단 '+JT+': 2 L 이상 필요하면 수혈 고려','c'),('0.45','0.45%는 저장액 – 소생 수액 아님','k'),('포도당','삼투성 이뇨로 저혈량 악화·소변량 혼란','w'),('glucose','삼투성 이뇨로 저혈량 악화','w'),('0.9%','다량이면 고염소혈증성 산증 – LR이 더 이상적','c'),('blood','초기엔 결정질액','w')],
'allen':[('우측 radial','정답 – Allen test 정상(10초 이내) 쪽의 요골동맥('+SH+' p.31–33)','c'),('ulnar','A-line은 요골동맥에','c'),('좌측 radial','좌측은 30초 – 측부순환 불량','c'),('brachial','요골동맥이 우선','c')],
'art':[('radial','정답 – 요골동맥('+SH+' 「보통 radial을 많이 하고 안 되면 brachial」)','c'),('ulnar','요골이 우선','c'),('brachial','요골이 안 될 때','c'),('dorsalis','가능하나 1차 아님','c'),('femoral','깊고 감염 위험 – 1차 아님','k')],
'pcwp':[('pcwp','정답 – PCWP는 LA pressure·LVEDP 간접 반영('+SH+' p.22)','c'),('cvp','CVP는 우심 상태만 반영('+SH+' p.34)','c'),('direct','동맥압 측정','c'),('blood gas','가스 교환 평가','k'),('oxymeter','산소포화도','k')],
'uo':[('소변','정답 – 수액 적절성의 가장 좋은 지표 = 소변량('+SH+' 0.5 mL/kg/h 이상; '+JT+' endpoint >0.5 mL/kg/h)','c'),('맥박','쇼크 정도를 제대로 반영 못함','w'),('혈압','수액 후 혈압만으로는 부족','c'),('호흡','지표 아님','w'),('산소','지표 아님','w'),('이산화탄소','지표 아님','w'),('ph','지표 아님','w'),('체온','지표 아님','w'),('중심정맥압','CVP 2는 여전히 낮음 – 순환혈액량과 상관 떨어짐('+SH+' p.34)','c')],
'cvp12':[('부족','정답(해당하지 않음) – 수액 부족이면 CVP는 낮아짐','c'),('ventilator','양압 환기 → CVP 상승','c'),('기흉','긴장성 기흉 → CVP 상승','c'),('심낭','심낭압전 → CVP 상승','k'),('영점','영점 오류 → 잘못 높게 측정','w')],
'brady':[('norepinephrine','서맥 교정 약 아님','k'),('atropine','정답 – 서맥 1차 atropine(정연준 강의록; ACLS 서맥도 atropine 먼저)','k'),('isoproterenol','서맥 2차','w'),('dopamine','서맥에서 atropine 후 고려','k'),('epinephrine','서맥에서 atropine 후 고려','k'),('norepinephrine','서맥 교정 약 아님','k')],
'tx16':[('hyperlac','틀림 – hyperchloremic metabolic acidosis 때문에 LR·Plasmalyte','c'),('혈관수축제를','틀림 – 수액 먼저','c'),('colloide','정답 – 교질액 이득 없음('+JT+')','c'),('도파민','틀림 – NE 1차, dopamine 자제','c'),('심근','틀림 – 필요하면 inotrope(dobutamine)로 CO 증가','c')],
'sirs':[('체온','SIRS 항목 맞음('+SH+' p.14)','c'),('심박수','SIRS 항목 맞음','c'),('호흡수','SIRS 항목 맞음','c'),('백혈구','SIRS 항목 맞음(>10% immature 포함)','c'),('혈당','정답(옳지 않음) – 혈당은 SIRS 항목 아님','c')],
'septic':[('early septic','정답 – 수술 후 발열·오한·빈맥·저혈압 + 따뜻하고 홍조 = 초기(hyperdynamic) 패혈성 쇼크','c'),('late septic','후기는 혈관 수축·차가운 피부(hypodynamic)','w'),('septic','정답 – 따뜻한 사지·발열 = 패혈성 쇼크('+JT+' 약 41:14)','c'),('hypovolemic','차갑고 창백한 피부','c'),('neurogenic','척수 손상·서맥','c'),('cardiogenic','차고 축축한 피부','c'),('anaphylactic','노출력·두드러기','c')],
'neuro':[('norepinephrine','정답 – 수액으로 안 오르면 승압제('+JT+': MAP 85–90, 수액만 몽땅 주면 폐부종 → 바로 승압제)','c'),('노르에피네프린','정답 – 수액으로 안 오르면 승압제('+JT+')','c'),('교질','교질액 이득 없음','c'),('혈액제재','출혈 소견 없음','c'),('digit','적응증 아님','k'),
  ('steroid','스테로이드(methylprednisolone)는 척수 손상 자체용·논란, 저혈압 치료 아님('+JT+')','c'),('스테로이드','척수 손상 자체용·논란 – 저혈압 치료 아님','c'),('atropine','서맥일 때 – 이 환자 맥박 90','c'),('아트로핀','서맥일 때 – 이 환자 맥박 90','c'),('dopamine','dopamine 자제('+JT+')','c'),('도파민','dopamine 자제('+JT+')','c'),('디지탈','적응증 아님','k')],
'neurotx':[('혈액','정답(적당하지 않음) – 출혈 없는 신경성 쇼크, 혈액 투여 불필요','w'),('epinephrine','vasoconstrictor(fluid로 안 될 때) – 적당','w'),('trendelenburg','다리 거상·Trendelenburg – 적당','w'),('ventilation','적당','w'),('hypothermia','저체온 방지 – 적당','w')],
'def':[('perfusion','정답 – 쇼크 = 조직 관류·산소 전달 부족('+JT+' 약 00:45, '+SH+' p.3)','c'),('hypotension','혈압이 정상인 보상성 쇼크도 있음','c'),('blood volume','저혈량성 쇼크만의 기전','c'),('atrial','정의 아님','k'),('cardiac output','분배성은 CO가 늘기도 함','c')],
'biochem':[('질소','세포 파괴·단백 분해 → 음성 질소 평형(옴)','w'),('glycogen','간·근육 glycogenolysis 증가(옴)','w'),('insuline','정답(볼 수 없음) – 고혈당·이화 상태와 반대','w'),('칼','세포 파괴 → 고칼륨(옴)','w'),('혐기성','혐기성 대사 증가(옴) – '+JT+' ATP 고갈·젖산','c')],
'surg':[('hypovolemic','정답 – 외과에서 가장 흔함(정연준 강의록) – 단 '+JT+'은 병원 전체로는 분배성(패혈성)이 가장 많다고 함','c'),('septic','전체 쇼크 중엔 가장 많음('+JT+' 약 06:37) – 「외과에서」는 저혈량성','c'),('neurogenic','드묾','w'),('cardiogenic','외과에서 가장 흔하진 않음','w'),('anaphylactic','드묾','w')],
'dopa':[('norepinephrine','α 위주 혈관수축(+β1)','c'),('dobutamine','β1 inotrope(+혈관 확장) – 용량별 혈관수축 없음','c'),('dopamine','정답 – 저용량 dopaminergic(혈관 확장)·중간 β1(강심)·고용량 α(수축)','c'),('epinephrine','용량별 강심·수축 – 혈관 확장 작용은 없음','w'),('norepinephrine','α 위주 혈관수축(+β1)','c'),('vasopressin','V1 – 혈관수축만','c')],
'svo2':[('septic','정답 – 세포의 O2 이용 장애 → A-V O2 차 좁아짐, 정맥혈 산소 높음','w'),('anaphylactoid','항상은 아님','w'),('hemorrhagic','O2 추출 증가 → 정맥 산소 낮음('+SH+' p.6 SvO2↓)','c'),('cardiogenic','O2 추출 증가 → 정맥 산소 낮음','c'),('neurogenic','항상은 아님','w')],
}
def _x(f,ch):
  rules=R[f.split('-',1)[1]]
  out=[]
  for c in ch:
    lc=c.lower()
    for k,t,g in rules:
      if k.lower() in lc: out.append((t,g)); break
    else: raise KeyError((f,c))
  return out
X={}
_seen=set()
for sec,f,y,n,stem,ch,ans,basis,notes,prof in y_shock.Y:
  if not ch: continue
  X.setdefault((f,y,n),_x(f,ch))
# AG: 숫자 선지 – 정답 숫자만 따로 표시
for (f,y,n),v in list(X.items()):
  if f=='shk-ag':
    ch=[c for s,ff,yy,nn,st,c,a,*_ in y_shock.Y if (ff,yy,nn)==(f,y,n)][0]
    a=[a for s,ff,yy,nn,st,c,a,*_ in y_shock.Y if (ff,yy,nn)==(f,y,n)][0][0]
    X[(f,y,n)]=[(('정답 – ' if i+1==a else '틀림 – ')+'AG = Na − Cl − HCO3(K 제외), 정상 12±4','w') for i in range(len(ch))]
