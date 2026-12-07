# 티야 사진 문제(사용자 12/7 「티야에 사진 문제도 넣어도 돼 – 필요하면 넣으라는 거야」) – 그룹 d
# 강의록 쪽 이미지에서 그림을 잘라 정답 이름표·글씨는 흰 상자로 가림(img/pic-d-NN.jpg, yimg_pic_d.py).
# 정답은 항상 1번 자리(빌드가 섞음). 수치·사실은 강의록·STT 그대로.
T = '티야'
TQ = {
'q24_tox': [
# ── 중독 p.40 예제(빨간 밑줄 「전장관 세척」, 활성탄 X) + p.42 복부 X선
(T,'pic-d-01','[사진] 10주 임산부가 남편과 싸운 뒤 집에 있던 알약 40알을 삼키고 왔다. 구토·구역을 동반한 복통, BP 70/40 mmHg, HR 110회/분, 대사성 산증이다. 복부 단순촬영(초록 원)을 보고 고른 소견과 치료로 옳은 것은?',
 ['좌상복부(위)에 철분제로 보이는 알약 다수 – 전장관 세척',
  '좌상복부(위)에 철분제로 보이는 알약 다수 – 활성탄 투여',
  '횡격막 아래 유리 공기(free air) – 즉시 개복술',
  '장 마비로 늘어난 장 고리 – 푸로세마이드 투여',
  '특이 소견 없음 – 신대체 요법(혈액투석)'],1,
 '강의록 p.40 예제: 「복부 단순촬영 상 좌상복부에 철분제로 보이는 알약이 다수 확인 … 치료는? ① 활성탄 ② 푸로세마이드 ③ 신대체 요법 ④ 전장관 세척 ⑤ Sodium bicarbonate – 정답 ④ 전장관 세척」(사용자 빨간 밑줄 ④, 활성탄에 빨간 X). p.42 「Surgical decontamination in ferrous sulfate intoxication」 복부 X선 – Most tablets remained inside the stomach(위 안의 방사선 비투과성 알약 덩어리, 내시경 사진). 전장관 세척 적응증은 철 섭취·body packer/stuffer·서방정(p.34, STT 약 54:41–57:25), 활성탄은 금속에 효과 없음(p.27·32, 약 51:44).',
 ['정답 – p.40 예제 정답 ④, p.42 X선.','활성탄은 금속(철)에 효과 없음 – 예제에서 빨간 X.','사진은 위 안의 알약 덩어리 – free air 아님.','푸로세마이드는 예제의 오답 ②.','신대체 요법은 예제의 오답 ③ – 사진에 알약이 보임.'],
 '강의록 「중독학 총론 및 각론」 p.40 (예제·빨간 밑줄) · p.42 그림 · STT 약 54:41–57:25'),
# ── 중독 p.95 Rumack-Matthew 노모그램
(T,'pic-d-02','[사진] 아세트아미노펜을 먹은 시각을 정확히 아는 환자에서 복용 12시간 뒤 혈중 농도가 45 μg/mL였다. 강의록 노모그램(이름표 가림)으로 판단한 것으로 옳은 것은?',
 ['실선(치료선) 위에 있으므로 NAC 치료를 시작한다',
  '점선 아래에 있으므로 NAC 없이 관찰한다',
  '실선 아래에 있으므로 NAC 없이 퇴원시킨다',
  '4시간 이내 농도가 아니므로 노모그램을 쓸 수 없다',
  '24시간이 지나야 적용하므로 12시간 뒤 다시 잰다'],1,
 '강의록 p.95: Nomogram – 「아세트아미노펜 복용 후 4시간–24시간까지의 혈중 농도에 근거하여 적용」, 4시간 이내 농도는 음독 여부 진단에 도움(100 μg/mL 이하면 심각한 음독 배제), 노출시간을 알 수 없을 때는 노출 후 8시간 이내로 보고 결정점 이상이면 NAC 치료 시작. 그림: 점선 = Rumack-Matthew line(4시간 200), 실선 = Treatment line(4시간 150) – 「Treatment should be administered if level is above solid line」. 실선은 4시간 150 → 8시간 약 75 → 12시간 약 37이므로 12시간 45 μg/mL는 실선 위(점선 50보다는 아래). 교수님 약 01:31:24–01:37:09(NAC 치료).',
 ['정답 – 실선(치료선) 위면 치료.','기준은 점선(Rumack-Matthew line)이 아니라 실선(Treatment line).','12시간 45 μg/mL는 실선(약 37) 위.','노모그램은 4–24시간 농도에 적용.','24시간까지의 농도에 적용 – 12시간이면 바로 판단.'],
 '강의록 「중독학 총론 및 각론」 p.95 그림 · STT 약 01:31:24–01:37:09'),
],
'q23_face': [
# ── 안면 손상 p.19 Facial nerve(빨간 「기출」, zygomatic 형광펜·빨간 「기출」)
(T,'pic-d-03','[사진] 강의록 안면신경 분지 그림(이름표 가림)이다. 주황색 가지가 손상되었을 때의 지배 근육과 증상으로 옳은 것은?',
 ['눈둘레근(orbicularis oculi) – 눈을 완전히 감지 못함(토끼눈)',
  '이마근(frontalis) – 이마 주름 소실·눈썹 처짐',
  '입둘레근(orbicularis oris)·볼근 – 입꼬리를 올리지 못함',
  '아랫입술내림근(depressor labii inferioris) – 아랫입술 비대칭',
  '넓은목근(platysma) – 목 앞 피부 처짐'],1,
 '강의록 p.19(빨간 「기출」 두 군데, Zygomatic branches – Orbicularis oculi 형광펜): 보라 Temporal(frontalis, orbicularis oculi, corrugator supercilii) / 주황 Zygomatic(orbicularis oculi) / 초록 Buccal(orbicularis oris, buccinator, zygomaticus) / 파랑 Marginal mandibular(mentalis, depressor labii inferioris, depressor anguli oris) / 빨강 Cervical(platysma). p.23: orbicularis oculi 가지 손상 → incomplete eye closure(lagophthalmos) → corneal exposure. 교수님 약 10:06 「자이고매틱 브랜치도 오비큘라리스 오큘라이 … 눈을 감는 거 … 이 두 가지(temporal·zygomatic)는 특히 잘 알고 있어야」.',
 ['정답 – 주황 = zygomatic branch.','보라(temporal branch).','초록(buccal branch).','파랑(marginal mandibular branch).','빨강(cervical branch).'],
 '강의록 「안면 손상」 p.19 (빨간 「기출」) 그림 · STT 약 10:06'),
# ── 안면 손상 p.36 Facial skeleton – 구멍(STT 17:42 「신경과 구멍의 위치 … 알아야」)
(T,'pic-d-04','[사진] 강의록 얼굴뼈 그림에서 A·B·C로 이름표를 가린 세 구멍 중 B로 나오는 신경과 그 감각 영역으로 옳은 것은?',
 ['눈확아래신경(infraorbital nerve, V2) – 뺨·코 옆·윗입술·윗니',
  '눈확위신경(supraorbital nerve, V1) – 이마·윗눈꺼풀',
  '턱끝신경(mental nerve, V3) – 아랫입술·턱',
  '안면신경 볼가지(buccal branch, VII) – 뺨 감각',
  '광대얼굴신경(zygomaticofacial nerve, V2) – 아랫입술·턱'],1,
 '강의록 p.36 Facial Skeleton: A = Supraorbital notch(foramen) 안와위패임, B = Infraorbital foramen 안와아래구멍, C = Mental foramen 턱끝구멍. p.37 Sensory innervation(V1 supraorbital, V2 infraorbital, V3 mental), p.57 「Infraorbital nerve injury: hypoesthesia or anesthesia of the ipsilateral medial cheek, lateral nasal wall, upper lip, and maxillary teeth」. 교수님 약 17:42 「담당하는 신경과 구멍의 위치 같은 경우는 좀 알아야 되고 … 인프라오비탈 포라멘 … 뺨 코 외연 그리고 윗입술 때로는 윗치아 … 센서리 이너베이션은 페이셜 너브하고는 상관이 없고 5번 신경의 다 가지들」.',
 ['정답 – B = infraorbital foramen.','A(supraorbital notch).','C(mental foramen).','감각은 V번 – 안면신경(VII)과 무관.','zygomaticofacial foramen은 광대뼈의 다른 구멍이고 아랫입술·턱은 mental.'],
 '강의록 「안면 손상」 p.36–37·57 그림 · STT 약 17:42'),
# ── 안면 손상 p.61 Mandible fracture 빈도(형광펜)
(T,'pic-d-05','[사진] 강의록 아래턱뼈 부위별 골절 빈도 그림에서 「?」로 이름표와 숫자를 가린 부위에 대한 설명으로 옳은 것은?',
 ['관절돌기(condyle) – 약 36%로 가장 흔한 골절 부위',
  '근육돌기(coronoid process) – 약 36%로 가장 흔한 골절 부위',
  '관절돌기(condyle) – 약 3%로 드문 골절 부위',
  '아래턱뼈 가지(ramus) – 약 20%로 두 번째로 흔함',
  '아래턱뼈 각(angle) – 약 21%로 가장 흔한 골절 부위'],1,
 '강의록 p.61 Fracture frequency(descending, 형광펜): Condyle(36%) > Body > Angle > Symphysis > Ramus > Alveolus > Coronoid process. 그림 2-3-27: 관절돌기 36%, 본체 21%, 각부 20%, 가지부 3%, 이틀뼈 3%, 근육돌기 2%. 교수님 약 28:20 하악은 「주로 두 군데가 같이 부러져요 … 한 군데만 보여도 … 잘 생각해봐야 돼요」, p.68 condyle CT(「TY!!!!!!!」).',
 ['정답 – ? = 관절돌기 36%.','근육돌기는 2%로 가장 드묾.','관절돌기는 36%(가장 흔함).','가지부는 3%.','각부는 20%, 본체가 21%.'],
 '강의록 「안면 손상」 p.61 (형광펜) 그림 · STT 약 28:20'),
],
'q22_vasc': [
# ── Trauma Intervention p.16 골반 CT·혈관조영
(T,'pic-d-06','[사진] 골반 골절 환자의 조영증강 CT(왼쪽)와 혈관조영(가운데·오른쪽)이다. 화살표 소견과 오른쪽 사진에서 시행한 처치로 옳은 것은?',
 ['조영제 유출(extravasation) – 내장골동맥 경동맥 색전술',
  '조영제 유출(extravasation) – 골반 패킹 후 개복술',
  '정맥총(venous plexus) 출혈 – 내장골동맥 경동맥 색전술',
  '대동맥 가성동맥류 – 흉부 대동맥 스텐트그라프트(TEVAR)',
  '혈관 연축(vasospasm) – 경과 관찰 후 혈관조영 반복'],1,
 '강의록 p.16 「Pelvis – Angiography and transarterial embolization for internal iliac artery」 그림(CT·angio 화살표 = 조영제 유출, 색전 후 사라짐): angiography상 출혈병소가 명확한 경우 시행(형광펜, 필기 「cutting → 뒤에서 emboli」), 명확하지 않으면 경험적 색전술 / Recommendation: embolization for pelvic trauma should be first-line therapy and the standard of care over surgery(D, strong). p.14: 골반 출혈 대부분은 정맥·골성이지만 수액·수혈 무반응이면 동맥 출혈원 70% 이상. 교수님 약 33:37–34:34.',
 ['정답 – 출혈 병소가 명확 → 내장골동맥 TAE.','골반 외상은 색전술이 수술보다 1차(first-line).','정맥총 출혈은 동맥 색전 대상이 아님 – 사진은 동맥상 조영제 유출.','TEVAR는 흉부 대동맥(p.12–13).','병소가 보이고 색전 후 사라짐 – 관찰 아님.'],
 '강의록 「Trauma Intervention」 p.16 (형광펜·필기) 그림 · STT 약 33:37–34:34'),
# ── Trauma Intervention p.35 Hybrid ER(제목 형광펜)
(T,'pic-d-07','[사진] DCIR(damage control interventional radiology) 슬라이드의 사진이다. 이 방의 이름과 특징으로 옳은 것은?',
 ['하이브리드 응급실 – 환자를 옮기지 않고 같은 테이블에서 CT·수술·색전술',
  '하이브리드 응급실 – CT를 찍은 뒤 혈관조영실로 옮겨 색전술',
  '혈관조영실 – 같은 테이블에서 색전술만 하고 수술은 수술실로 이동',
  '외상 수술실 – 수술 중 필요하면 CT실로 옮겨 재촬영',
  'CT실 – CT 직후 침대째 혈관조영실로 옮겨 색전술'],1,
 '강의록 p.35 Damage Control Interventional Radiology: Hybrid emergency room – Computed Tomography, Damage Control Surgery, and Transcatheter Arterial Embolization – On the same table in the same room without transferring the patient(사진: CT 갠트리 + C-arm 혈관조영 장비 + 수술대). 교수님 약 45:53 하이브리드 ER – 같은 방·같은 테이블. p.33(빨간 ★) DCIR 「하이브리드 오퍼레이션이죠. 중요합니다」(약 43:05–44:58).',
 ['정답 – p.35.','옮기지 않는 것이 핵심(without transferring).','수술도 같은 방·같은 테이블.','CT·색전술·수술을 한 방에서.','이동 없이 한 방.'],
 '강의록 「Trauma Intervention」 p.35 (형광펜) 사진 · STT 약 45:53'),
],
'q26_preop': [
# ── 마취 후 호흡기계 합병증 p.7(기도 폐쇄 원인) · p.9 처치
(T,'pic-d-08','[사진] 마취에서 깨어나던 아이가 흡기 협착음과 함께 숨을 들이쉬지 못한다. 후두를 위에서 본 그림 중 B(설명 가림)에 해당하는 상태와 처치로 옳은 것은?',
 ['성대문 연축(laryngospasm) – 양압환기 + 성대문연축패임 spot 압박',
  '성대문 연축(laryngospasm) – 즉시 기관튜브 제거 후 관찰',
  '정상 흡기 때 열린 성대 – 산소 마스크만 유지',
  '후두덮개염(epiglottitis) – 항생제 정주 후 관찰',
  '기관지 연축(bronchospasm) – 마취 심도를 얕게 유지'],1,
 '마취 후 강의록 p.7 기도 폐쇄 원인: 인두 근육의 긴장도 소실, 성대문 연축(laryngospasm) – 그림 A Normal larynx(vocal cords open during normal inspiration), B Laryngospasm(sudden closure of vocal cords). 증상: 흡기 중 흉곽·복부 부조화, suprasternal notch 함몰, 흡기 협착음. p.9 원인 = 얕은 마취상태에서의 기관튜브 제거·분비물에 의한 후두주위 자극 / 처치 = 1. 기도유지 및 지속적 양압환기 2. 성대문연축패임 spot을 강하게 압박. STT 2교시 약 40:16 「기도 폐쇄, 저환기, 저산소혈증 … 집중적으로 설명」, 약 43:05 Larson spot.',
 ['정답 – B = 성대가 닫힘(p.7), 처치 p.9.','얕은 마취에서 튜브 제거는 원인(p.9).','열린 성대는 A(정상).','강의록 그림은 성대 닫힘(laryngospasm).','기관지 연축은 깊은 마취로 대처(마취 전 p.19) – 그림은 성대.'],
 '강의록 「마취 후 호흡기계 합병증」 p.7·9 그림 · STT 2교시 약 40:16·43:05'),
],
}
