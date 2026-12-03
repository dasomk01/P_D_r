# 🔥 출제경향 예상문제 – 신진용(12/3 1교시 안면 손상). 근거 발언(STT):
#  약 20:13 「블로우아웃 프랙처는 시험 내기도 좋고 공부할 것들이 딱 정해져 있는데」
#  약 29:38 마무리 정리 「트라우마틱 타투를 빨리 제거해줘야 된다는 거 / 페이셜 너브 브랜치마다 담당하는 근육들 … 어떤 신경의 손상인지 / 페로티드 덕트 인저리는 어디에서 발생을 하고 어떻게 진단하는지 / 골절과 관계된 … 감각 신경 / 안와골절에서 특이적으로 나타날 수 있는 … 오큘로카디악 리플렉스 같은 거 어떻게 해줘야 되는지 / 자이고마 프랙처는 아마 보면 알 수 있을 것」
#  + 학습지 2025: 신진용 출제 2문항(안면신경 손상 복원 위치, oculocardiac reflex) 모두 강의록 형광펜·빨간 글씨에서 나옴.
# 사실·수치는 강의록(「Facial Injuries 신진용」 쪽)·STT에 있는 것만. 기존 티야(q23_face)와 다른 증례·각도로.
def C(q, t, pg): return '🔥출제경향 신진용 – 「' + q + '」(STT 12/3 약 ' + t + ') · 강의록 p.' + pg
G = '🔥 예상 근거: 교수님이 수업 끝(약 29:38)에 「이런 걸 알아야 된다」고 직접 꼽은 목록 + 2025 기출(안면신경 복원 위치·OCR)이 강의록 형광펜 문장 그대로 출제됨.\n'
TQ = {'q23_face': [
('출제경향','cg-f-01','12세 아이가 축구 중 팔꿈치에 눈을 맞았다. 위를 보게 하면 한쪽 눈이 올라가지 않고 구역·구토가 나며, 맥박 48회/분, 혈압이 떨어져 있다. CT에서 뚜렷한 골절편은 보이지 않는다. 가장 적절한 판단은?',
 ['외안근이 끼인 안와 바닥 골절과 oculocardiac reflex – 응급 수술','CT에 골절이 없으므로 뇌진탕으로 보고 입원해 경과 관찰','미주신경성 실신이므로 수액만 주고 증상이 좋아지면 귀가','안구 타박에 의한 복시이므로 수개월 기다린 뒤 외안근 수술','부종이 완전히 빠지는 2주 뒤로 안와 재건 수술을 예약'],1,
 G+'교수님(약 20:13): 「블로우아웃 프랙처는 시험 내기도 좋고 … 위를 쳐다보라고 했을 때 … 올라가질 않고 … muscle entrapment … 응급 수술의 근거」, 약 22:30: 「눈을 움직여보라고 했을 때 움직임이 제한이 생기면서 … 브래디카디아가 생기고 … 근육이 골절편 사이에 꽉 껴 있어가지고 … 8시간, 6시간 최대한 빨리 수술」, 약 23:30: 「골절된 부분이 명확하게 보이진 않으면서 … 껴있는 … 정상처럼 보이기도」. 강의록 p.49: children – scissoring of the inferior rectus, 「frequently with no other radiographic evidence of bony disruption」, OCR(nausea, bradycardia, hypotension), ideally within 8 hours.',
 ['정답 – trapdoor 끼임 + OCR → urgent(p.49).','CT 정상이 흔함 – 증상이 우선.','근육 허혈을 놓침.','복시를 기다리는 건 끼임이 없을 때(p.47).','끼임은 8시간 내가 이상적.'],
 C('블로우아웃 프랙처는 시험 내기도 좋고','20:13–23:30','44–51')),
('출제경향','cg-f-02','오토바이 사고로 아스팔트에 얼굴이 쓸려 3시간 뒤 응급실에 왔다. 뺨 찰과상에 검은 입자가 박혀 있다. 교수님이 「중요한 포인트」라고 한 처치는?',
 ['지금(12시간 이내) 멸균 brush로 scrub하고 fine forceps로 입자를 모두 제거','상피화가 끝난 뒤 흉터가 남으면 그때 레이저로 입자 제거','입자 위로 hydrocolloid를 붙여 덮어 두고 1주 뒤 재평가','항생제만 주고 박힌 입자는 딱지와 함께 자연 배출을 기다림','입자는 그대로 두고 주변 피부를 당겨 덮어 일차 봉합'],1,
 G+'교수님(약 03:46): 「트라우마틱 타투가 생기지 않기 위해서는 그런 찰과상의 이물질 같은 것들을 바로 제거를 해줘야 되는데 … 스크럽 … 파인 포셉 … 12시간 이내에 시행을 해줘라라고 얘기하고 있고 중요한 포인트가 될 것 같습니다」, 정리(약 29:38): 「트라우마틱 타투 … 빨리 우리가 제거를 해줘야 된다는 거」. 강의록 p.12(「point」 필기): Within 12 hours of injury: scrub with a sterile brush and remove fine particles with fine forceps, or debride.',
 ['정답 – early mechanical removal within 12 h(p.12).','치유되면 입자가 고정 → 영구 문신(p.12).','덮으면 입자가 그대로 남음.','자연 배출되지 않음.','이물 제거가 먼저(p.12).'],
 C('트라우마틱 타투를 빨리 제거를 해줘야 된다는 거','03:46·29:38','6·12')),
('출제경향','cg-f-03','턱선을 따라 난 열상 뒤 웃을 때 아랫입술 한쪽이 내려가지 않는다. 손상 분지와 그 지배근의 짝으로 옳은 것은?',
 ['Marginal mandibular – depressor anguli oris·labii inferioris','Buccal branch – orbicularis oculi','Zygomatic branch – frontalis','Temporal branch – platysma','Cervical branch – mentalis와 depressor anguli oris'],1,
 G+'교수님 정리(약 29:38): 「페이셜 너브마다 브랜치마다 담당하는 근육들 그리고 … 근육 손상이 있을 때 어떤 신경의 손상인지도 알 수 있어야」. 강의록 p.19: Temporal – frontalis, orbicularis oculi, corrugator supercilii / Zygomatic – orbicularis oculi / Buccal – orbicularis oris, buccinator, zygomaticus / Marginal mandibular – mentalis, depressor labii inferioris, depressor anguli oris / Cervical – platysma. p.23: 「Laceration along the mandible: suspect marginal mandibular branch injury」.',
 ['정답 – p.19·23.','orbicularis oculi는 zygomatic(·temporal).','frontalis는 temporal.','platysma는 cervical.','mentalis·DAO는 marginal mandibular.'],
 C('브랜치마다 담당하는 근육들','29:38·09:13','19·23')),
('출제경향','cg-f-04','깨물근 위 뺨 깊은 열상에서 맑은 액체가 계속 흐른다. 교수님이 「어디에서 발생하고 어떻게 진단하는지」 알아야 한다고 한 이 손상을 확인하는 방법은?',
 ['위턱 둘째 어금니 맞은편 볼 점막 구멍에 관을 넣고 methylene blue 주입','아래턱 앞니 뒤 혀밑 언덕 구멍에 관을 넣고 methylene blue 주입','상처 쪽에서 methylene blue를 넣어 콧구멍으로 나오는지 확인','눈물점에 실리콘 튜브를 넣어 상처로 나오는지 확인','경부 CT 조영술로만 확인하고 상처는 바로 봉합'],1,
 G+'교수님 정리(약 29:38): 「페로티드 덕트 인저리는 어디에서 발생을 하고 어떻게 진단하는지」. 약 09:13: 이주에서 윗입술 중간까지 이은 선을 따라 주행, 약 12:25–13:22: 「세컨 몰라의 맞은편 점막 … 오리피스 … 실리콘 튜브를 그 안쪽으로 쭉 넣어 … 메틸렌블루라는 염색약을 입 안쪽에서 쏘면 운두 쪽으로 염색약이 쫙 나오는」. 강의록 p.25(clear fluid → duct injury), p.27(cannulate orifice opposite the maxillary second molar, 0.5 mL methylene blue).',
 ['정답 – p.27.','혀밑 언덕은 악하선관.','방향이 반대(입안 → 상처).','눈물점은 눈물소관(p.17).','진찰·cannulation으로 진단.'],
 C('페로티드 덕트 인저리는 어디에서 발생을 하고 어떻게 진단하는지','29:38·12:25','25·27')),
('출제경향','cg-f-05','안면 외상 환자의 감각 이상 부위와 손상 신경·나오는 구멍의 짝으로 옳은 것은?',
 ['이마·윗눈꺼풀 – supraorbital nerve(V1) – supraorbital notch(foramen)','뺨·윗입술 – mental nerve(V3) – mental foramen','아랫입술·턱 – infraorbital nerve(V2) – infraorbital foramen','이마 – 안면신경 temporal branch – stylomastoid foramen','윗니 – inferior alveolar nerve(V3) – mental foramen'],1,
 G+'교수님 정리(약 29:38): 「골절과 관계된 … 감각 신경 같은 거」, 약 17:42: 「담당하는 신경과 구멍의 위치 같은 경우는 좀 알아야 되고 … 수프라오비탈 노치 또는 포라멘 … 위 안 쪽과 위쪽의 감각 / 인프라오비탈 포라멘 … 뺨 코외연 그리고 윗입술 때로는 윗치아 / 멘탈 포라멘 … 아랫입술 그리고 아래 턱 … 센서리 이너베이션은 페이셜 너브하고는 상관이 없고 5번 신경의 다 가지들」. 강의록 p.36–37·57·65.',
 ['정답 – V1 supraorbital(p.37).','뺨·윗입술은 infraorbital(V2).','아랫입술·턱은 mental(V3).','감각은 V – 안면신경 아님.','윗니는 V2(infraorbital), IAN은 아랫니.'],
 C('담당하는 신경과 구멍의 위치 같은 경우는 좀 알아야 되고','17:42·29:38','36–37·57·65')),
('출제경향','cg-f-06','안와 골절 환자에서 oculocardiac reflex가 나타났을 때의 설명으로 옳은 것은?',
 ['끼인 근육의 자극이 V1 구심로로 들어가 미주신경 원심로로 서맥을 일으키며, 근육 허혈 전에 빨리 풀어줘야 한다','시신경 자극으로 빈맥·고혈압이 생기므로 β차단제로 조절한 뒤 2주 뒤 수술한다','안면신경 자극으로 생기므로 안면신경 감압술이 필요하다','교감신경 반사이므로 근육 끼임과 무관하게 수액만 준다','동공 반사이므로 안과적 산동제 점안으로 해결된다'],1,
 G+'교수님 정리(약 29:38): 「안와골절에서 특이적으로 나타날 수 있는 … 오큘로카디악 리플렉스 같은 거 어떻게 해줘야 되는지」. 약 21:46: 「트라이제미널 너브 어퍼런트 pathway가 베이거스 너브 … pathway랑 되게 근접해 … 근육이 딱 껴 있는 경우에 … 베이거스 너브를 통해서 심장으로」, 약 22:30: 「근육 자체가 꽉 껴있으면 하이폭시아 … 다시 근육 기능이 돌아오지 않을 경우가 종종 있어 가지고 빨리빨리」. 강의록 p.48(afferent V1 → efferent X: bradycardia·arrhythmias·hypotension·asystole), p.49(ideally within 8 hours). 2025 객38(학습지)도 이 내용.',
 ['정답 – p.48–49.','고혈압이 아니라 저혈압·서맥, 수술은 urgent.','안면신경 무관.','미주신경(부교감) 반사, 끼임 해소가 핵심.','동공 반사 아님.'],
 C('오큘로카디악 리플렉스 같은 거 어떻게 해줘야 되는지','21:46–22:30·29:38','48–49')),
]}
