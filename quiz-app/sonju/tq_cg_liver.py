# 🔥 출제경향 예상문제 – 유희철(q21_liver, 12/1 4교시 복부 손상 – 실질장기·혈관).
# 근거: 수업 중 「가장 중요한 게 빨간 걸로」(약 25:11), 「반드시 30분이나 1시간 뒤에 재검사」(약 13:15), 「반드시 Closed observation」(약 19:16),
#      「vital sign이 stable한 사람을 검사에」(약 14:53), 「오늘 … 몇 가지 메뉴버들」(약 30:57), 「IAP가 얼마 이상이면 안 좋다 이런 것까지는 보십(시오)」(약 40:46)
#      + 학습지(유희철 출제 – 비수술적 치료 2가지 2016·2017·2018·2019·2021·2023, FAST 2018·2020·2022, Pringle 2020).
# 강의록 쪽 번호 = 「[2026 야첵] 복부손상(1T)_유희철.pdf」 쪽.
def H(q, t, p): return '🔥출제경향 유희철 – 「' + q + '」(STT 12/1 약 ' + t + ') · 강의록 p.' + p
TQ = {'q21_liver': [
('간 손상','cg-l-01','28세 남자가 교통사고로 왔다. 혈압 120/76 mmHg, 의식 명료, 우상복부 압통은 있으나 반발통은 없다. 복부 CT 소견이다(강의록 p.40). 비수술적 치료 여부를 정할 때 강의록 기준 5가지 중 「빨간 글씨」로 표시해 가장 중요하다고 한 두 가지는?',
 ['Hemodynamic stability · No clear indication for laparotomy','Normal mental status · Transfusion < 2 units','Low grade (1–3) · Transfusion < 2 units','Normal mental status · Low grade (1–3)','No contrast extravasation on CT · Low grade (1–3)'],1,
 '⭐ 강의록 p.40·56: ① hemodynamic stability ③ absence of a clear indication(peritoneal signs) for laparotomy – 빨간 글씨·체크 표시. 교수님(약 25:11): 「간과 비장 손상의 비수술적 치료 기준은 다섯 가지를 잡아놨고 그중에 가장 중요한 게 빨간 걸로 쓰여 있죠. 헤모다이나믹 스테이블. 그다음에 복강 내 동반장기 손상이 있을 때 … 나머지 세 가지도 고려」. 야마 「치료 방법을 결정하는데 가장 중요한 2가지」(2016–2023 반복) = 생체징후 안정·지속 출혈 여부 + 복강 내 동반 장기 손상 여부.',
 ['정답 – 빨간 글씨 ①·③.','②·⑤는 빨간 글씨 아님.','④·⑤는 빨간 글씨 아님.','②·④는 빨간 글씨 아님.','조영제 유출 없음은 비장 기준(p.54), 빨간 글씨는 hemodynamic stability뿐.'],
 H('그중에 가장 중요한 게 빨간 걸로 쓰여 있죠','25:11','40·56')),
('FAST','cg-l-02','혈역학적으로 안정된 둔상 환자의 첫 FAST에서 Morison pouch에 아주 소량의 저류액이 보여 의미가 불확실하다. 수업에서 강조한 다음 처치는?',
 ['Repeat FAST in 30–60 minutes to check for increasing fluid','Discharge – small amount needs no further evaluation','Immediate laparotomy in the emergency department','Diagnostic peritoneal lavage in all cases','Repeat ultrasound at the outpatient clinic in 1 week'],1,
 '⭐ 강의록 p.21: 초기에는 소량의 출혈을 진단할 수 없어 30분 간격으로 반복적으로 시행(필기 「반드시」, 빨간 동그라미). 교수님(약 13:15): 「소량의 fluid collection이 있을 때는 우리가 의미 있는 양이 아니면 반드시 30분이나 1시간 뒤에 재검사를 해서 추가적으로 fluid가 더 accumulation이 되는지를 확인」. p.14 알고리즘: 안정 + FAST 양성/애매 → CT, 음성 → 관찰·FAST 반복.',
 ['정답 – p.21 「반드시」.','반복 검사 없이 귀가 X.','안정 환자 – 개복 아님.','DPL은 요즘 거의 안 함.','30분–1시간 간격.'],
 H('의미 있는 양이 아니면 반드시 30분이나 1시간 뒤에 재검사','13:15','21')),
('복부 손상 진단','cg-l-03','복부 손상이 의심되는 외상 환자를 CT·MRI실로 보내기 전 수업에서 강조한 원칙은?',
 ['활력징후가 안정된 환자만 검사실로 보낸다','불안정할수록 빨리 CT를 찍어 손상을 확인한다','CT 전에 반드시 MRI로 췌관 손상을 먼저 본다','검사실에서는 의사 없이 보호자가 활력징후를 본다','FAST가 양성이면 혈역학과 관계없이 CT를 찍는다'],1,
 '⭐ 교수님(약 14:53): 「그 환자를 검사를 할 때는 항상 환자의 vital sign이 stable한 사람을 검사에 넘겨야지 응급실을 떠나는 순간은 의사가 없거든요 … 검사 보내고 나서 환자가 사망하면 안 되겠죠」. 강의록 p.27: CT should not be performed in unstable patients, who are best evaluated by exploratory laparotomy or DPL. p.14: 불안정 + FAST 양성 → laparotomy. (하기원 11/30 수업에서도 같은 내용 ⭐)',
 ['정답 – STT 약 14:53, p.27.','불안정하면 CT 금지.','MRI(MRCP)는 췌관 손상 의심 시 선택.','검사실엔 의사가 없음 – 그래서 안정 환자만.','불안정 + FAST 양성 → 개복.'],
 H('항상 환자의 vital sign이 stable한 사람을 검사에 넘겨야지','14:53','14·27')),
('간 손상','cg-l-04','간 손상으로 비수술적 치료 중인 환자에 대한 수업 내용으로 옳은 것은?',
 ['Monitor vitals and labs every 30–60 minutes; operate if bleeding persists','If stable, general ward with vital signs once daily','Continue nonoperative management despite ongoing transfusion','Embolization is not allowed once nonoperative management starts','Nonoperative management even where close observation is impossible'],1,
 '⭐ 교수님(약 19:16): 「non-surgical management는 반드시 Closed observation을 해서 30분이나 1시간 간격으로 Vital이 변하는지, Lab finding이 변하는지를 봐야 되고요. 출혈이 계속 진행되는 소견을 보일 때는 바로 서지컬 매니지먼트」; 약 26:16: 「close observation이 가능한 상태에서 non-surgical management를 하지, observation이 안 되고 그런 상황에서는 가능하면 surgical management」. 강의록 p.40 필기 「반드시 close 관찰, 출혈 지속 → 바로 수술처치」, p.59 guideline – ongoing bleeding(stable) → angiography/embolization, unstable → laparotomy.',
 ['정답 – STT 약 19:16, p.40 필기.','grade II 이상은 SICU, hourly vital(p.59).','transfusion < 2 units가 기준, 출혈 지속 → 수술.','색전술은 비수술 치료에 추가(p.44).','관찰 불가하면 수술 쪽(STT 약 26:16).'],
 H('반드시 Closed observation을 해서 30분이나 1시간 간격으로','19:16','40·59')),
('간 손상','cg-l-05','수업에 나온 술기(maneuver)와 목적을 바르게 짝지은 것은?',
 ['Pringle – hepatic inflow occlusion / Kocher – exposure of duodenum and pancreatic head','Pringle – exposure of duodenum and pancreatic head / Kocher – hepatic inflow occlusion','Pringle – hepatic vein and IVC outflow occlusion / Kocher – splenic hilum exposure','Pringle – celiac trunk ligation / Kocher – retrohepatic IVC exposure','Pringle – hepatic inflow occlusion / Kocher – pelvic retroperitoneum exposure'],1,
 '⭐ 교수님(약 30:57): 「오늘 … 몇 가지 메뉴버들이 나오는데 아까 프링글 메뉴버는 Liver inflow … 차단 얘기하고 코커 메뉴버는 Intraoperative evaluation을 해서 듀오데넘 … Pancreas head … 뒤쪽에 후복막 장기 그리고 혈관들을 … 익스플로레이션하는 방법」. 강의록 p.46 Pringle(간으로의 혈류를 일시적으로 차단, hepatic a.·portal v.), p.66 Kocher maneuver(posterior of the duodenal area). 야마 2020 객15(Pringle 그림, 오답 Kocher).',
 ['정답 – STT 약 30:57.','둘이 바뀜.','Pringle은 inflow(유입) 차단 – 간정맥 출혈은 Pringle로 안 멈춤.','강의 내용 아님.','Kocher는 십이지장·췌두부.'],
 H('오늘 … 몇 가지 메뉴버들이 나오는데','30:57','46·66')),
('복부구획증후군','cg-l-06','복부 외상 수술 후 환자의 방광압이 27 mmHg이고 핍뇨·기도압 상승이 있다. 강의록 IAP 등급과 처치로 옳은 것은?',
 ['Grade IV (> 25 mmHg) – decompression and tension-free temporary abdominal closure','Grade II (16–20 mmHg) – diuretics and observation','Grade III (21–25 mmHg) – tight fascial closure','Grade I (12–15 mmHg) – normal range, observation','Grade IV (> 25 mmHg) – fluid restriction and 24-hour observation'],1,
 '⭐ 강의록 p.80: IAP grade I 12–15, II 16–20, III 21–25, IV > 25 mmHg / ACS = IAP above 25–30 cmH₂O → severe organ dysfunction / 방광에 25 mL N/S 주입 후 측정. p.81: 감압술 시행, abdomen should never be closed under tension(임시 복벽 폐쇄). p.79 필기 「반드시 확인 → P↓ 방법」. 교수님(약 40:46–41:46): 「IAP가 얼마 이상이면 안 좋다. 이런 것까지는 보십(시오)」, 「반드시 감압술을 시행을 해주는 것이 원칙」.',
 ['정답 – p.80·81.','27 mmHg는 grade IV.','27 mmHg는 grade IV, 단단한 봉합 금지.','27 mmHg는 grade IV.','반드시 감압.'],
 H('IAP가 얼마 이상이면 안 좋다. 이런 것까지는 보십(시오) … 반드시 감압술','40:46–41:46','79–81')),
]}
