# 야마 선지별 해설 · 통증관리(y_pain). 태그 c=🎓올해 수업(두아람 12/8 1교시 「수술 후 통증치료」 강의록 43쪽·STT 00:01–47:17) / w=📚학습지에만 / k=🧠수업 외 지식
# 올해 강의록에 없는 것: 통증 전달 4과정(transduction~perception)의 정의 문장(p.34 그림에 단계 이름만), PCA 장점 목록(회복·소모량·합병증), 통증유발점 주사·근근막통증·목통증,
#   WHO 암성통증 5원칙(p.30은 3단계 사다리만), 통증일기·「언어숫자통증등급」 용어(올해는 숫자 통증 등급 NRS).
X = {}
X[('pain-type',2025,'객43')]=[
 ('틀림 – 유해수용체(nociceptor) 자극 = 유해 통증(nociceptive pain). 염증성은 inflammatory mediator 유리 → 유해수용체 sensitization(p.9 ★ 「TY 문제냄」)','c'),
 ('틀림 – 체성신경계 손상·질병 = 신경병성 통증(neuropathic pain)(p.9·13). 「유해 ↔ 신경병성」 바꿔치기','c'),
 ('정답 – 정서적·정신과적, 종교적, 인지·사회심리학적 요인(p.7 biopsychosocial, p.43 「통증은 주관적」). STT 약 06:27 「이런 문장들이 나온다면 이거는 맞는 말이야 … 시험 냈습니다」','c'),
 ('틀림 – 장기적으로 회복(recovery)과 예후(outcome)에 악영향(p.15 ★ 빨간 글씨 + 「TY」)','c'),
 ('틀림 – 이건 체성통증(somatic: sharp, well localized). 내장통증은 dull and aching, poorly localized(p.17 ★ 「냈어 → 구분」)','c')]
_CTRL=[
 ('맞음 – 통증 평가 도구 VAS·NRS·VRS·FRS(p.20), 「객관적 tool과 숫자화된 data」(p.43). 수업은 임상에서 NRS를 가장 많이 쓴다고 함(STT 약 24:19)','c'),
 ('맞음 – PCA 필요성: 개인간 진통제 요구량 차이 → individualized dosing(p.37 ★ 빨간 글씨). ※ STT 약 44:39 「PCA … 별표 쳐놨지만 이번엔 (시험엔) 안 했습니다」','c'),
 ('맞음 – 「수술의 종류 및 범위, 환자의 기저질환, 약물 알러지 등을 고려하여 선택」(p.38 ★ 빨간 글씨), 만성 신장 질환자 NSAID 제한(p.31)','c'),
 ('정답(틀린 설명) – 「다약제 병용이 단일 약제보다 더 유지(유리)」(p.38 빨간 글씨), multimodal: Analgesia↑ Side effect↓·Opioid 사용량↓(p.28·36, p.43 요약)','c'),
 ('맞음 – 천장효과(ceiling effect): 최대 투여량 이상으로 투여해도 진통효과는 늘지 않고 부작용만 증가(p.31 ★ 「TY 냄」, STT 약 38:03–38:55)','c')]
X[('pain-ctrl',2025,'객44')]=_CTRL
X[('pain-ctrl',2023,'객85')]=_CTRL
X[('pain-gen',2022,'객50')]=[
 ('틀림 – 수술 후 통증은 제5의 vital sign(p.15 ★)','c'),
 ('정답 – 조절되지 않는 급성 통증 → 대사적 스트레스 반응 가중, 회복·예후 악영향, 만성통증(CPSP)(p.15 ★). STT 약 16:21 「환자의 수술 결과가 나빠질 수 있어요」','c'),
 ('틀림 – 강도·표현이 매우 다양하고 모호(p.14), 주관적(p.6·43)','c'),
 ('틀림 – 약물치료·중재적 통증치료·물리재활치료·환자/가족 교육·심리사회적 지지(p.27)','c'),
 ('틀림 – 다학제적 접근·약제 병용(NSAIDs, acetaminophen, 항경련제 등)(p.28·29)','c')]
_PT={'Transduction':('침해자극 → 감각신경 말단에서 화학 반응이 전기 신호로 변환. 올해 p.34 그림 「Transduction – NSAIDs·Antihistaminics·Opioids·Local anesthetics」(피부 수용체 단계)','c'),
     'Translation':('통증 경로와 관계없는 말(단백질 번역 용어) – 학습지 해설','w'),
     'Perception':('주관적·감각적 경험이 가미된 인지 – 올해 p.34 그림 「Perception(Brain) – Opioids·α2 agonists·General anesthetics」','c'),
     'Modulation':('척수·시상 등에서 구심자극 입력 정도를 조절(descending inhibition). 올해 p.11 「Descending antinociceptive pathway (pain modulation)」, p.34 「Modulation – Opioids·α2 agonists·NMDA receptor antagonists」, STT 약 13:31 「디센딩 패스웨이가 pain modulation 통증을 조절」','c'),
     'Transmission':('감각신경계를 따라 신호가 척수로 전달. 올해 p.10 「Primary afferent neurons conduct encoded signals to … dorsal horn」, p.34 「Transmission – Local anesthetics·Opioids」','c')}
def _pt(ch,ans):
  return [(('정답 – ' if i+1==ans else '') + _PT[c.capitalize()][0], _PT[c.capitalize()][1]) for i,c in enumerate(ch)]
X[('pain-path',2021,'객2')]=_pt(['Transduction','Translation','Perception','Modulation','Transmission'],1)
X[('pain-path',2020,'객26')]=_pt(['Transmission','Translation','Perception','Modulation','Transduction'],4)
X[('pain-path',2019,'객5')]=_pt(['Transmission','Translation','Perception','Modulation','Transduction'],4)
X[('pain-path',2018,'객18')]=_pt(['transduction','translation','perception','modulation','transmission'],4)
X[('pain-path',2017,'객16')]=_pt(['Transduction','Translation','Perception','Modulation','Transmission'],4)
X[('pain-path',2013,'객22')]=_pt(['Transduction','Translation','Perception','Modulation','Transmission'],4)
# PCA – 올해 강의록 p.37–39(★)는 필요성·설정값(요구량·잠금 간격·지속 주입)만, 장점 목록은 학습지(손지선)에만.
_P_FAST=('회복이 빠름 – PCA 장점(학습지 손지선 강의록). 올해는 「통증 호소로부터 진통제 투여까지의 소요 시간은 수술 후 회복의 만족도에 중요」(p.37)','w')
_P_LESS=('진통제 소모량 감소 – PCA 장점(학습지). 올해 수업은 다약제 병용·부위마취와 함께 「opioid 사용량을 줄이는 것」이 목표(STT 약 46:24–47:17)','w')
_P_CPX=('합병증 발생 가능성은 감소 – PCA 장점(학습지)','w')
_P_TIME=('요구에서 투여까지의 시간은 감소 – 버튼을 누르면 bolus가 바로 들어감(p.38 ★ bolus/demand dose, STT 약 45:37)','c')
_P_ADAPT=('요구량 변화에 적극적 대처 가능 – 개인간 요구량 차이 → individualized dosing(p.37 ★), 버튼으로 추가 투여(p.38)','c')
X[('pain-pca',2021,'객3')]=[
 ('틀림 – '+_P_FAST[0],'w'),('정답 – '+_P_LESS[0],'w'),('틀림 – 합병증은 감소하는 것이지 아예 없는 것은 아님(학습지). 올해 수업: PCA 기계 고장으로 3–5일분이 하루에 들어가 호흡 억제(STT 약 41:51–42:45)','c'),
 ('틀림 – 통증이 조절되지 않으면 추가 진통제 필요(학습지). 올해 p.38 「Opioid ± NSAIDs ± adjuvant」','c'),('틀림 – '+_P_ADAPT[0],'c')]
X[('pain-pca',2020,'객27')]=[('틀림 – '+_P_FAST[0],'w'),('정답 – '+_P_LESS[0],'w'),('틀림 – '+_P_CPX[0],'w'),('틀림 – '+_P_TIME[0],'c'),('틀림 – '+_P_ADAPT[0],'c')]
_PCA5=[('정답 – '+_P_FAST[0],'w'),('틀림 – '+_P_LESS[0],'w'),('틀림 – '+_P_CPX[0],'w'),('틀림 – '+_P_TIME[0],'c'),('틀림 – '+_P_ADAPT[0],'c')]
for _y,_n in [(2019,'객6'),(2018,'객19'),(2017,'객17'),(2016,'객1'),(2012,'객15')]: X[('pain-pca',_y,_n)]=_PCA5
X[('pain-pca',2011,'객27')]=[('장점 아님 – 회복이 빠른 것이 장점(학습지)','w'),('장점 아님 – '+_P_LESS[0],'w'),('장점 아님 – '+_P_CPX[0],'w'),('장점 아님 – '+_P_TIME[0],'c'),('정답(장점) – '+_P_ADAPT[0],'c')]
# 통증유발점 주사 – 올해 수업에 없음(만성통증, 손지선 교수님 강의)
_T1=('틀림 – 스테로이드·보톡스는 기본적으로 섞지 않음(학습지 손지선 강의록). 올해 수업에 통증유발점 주사 없음','w')
_T2=('틀림 – 0.25–0.5% 리도카인(2%는 근육마취 시)(학습지)','w')
_T3=('틀림 – 보톡스는 효과 논란으로 쓰지 않음(학습지)','w')
_T4=('정답 – 통증유발점을 자극·자침하면 극심한 통증 재현이나 국소연축반응(local twitch response)(학습지)','w')
_T5=('틀림 – 두세 번 반응이 없으면 다른 부위(진단·치료법 변경)(학습지)','w')
for _y,_n in [(2021,'객4'),(2020,'객28'),(2019,'객7'),(2018,'객20'),(2017,'객18')]: X[('pain-tpi',_y,_n)]=[_T1,_T2,_T3,_T4,_T5]
X[('pain-tpi',2016,'객2')]=[_T1,('틀림 – 1%가 아니라 0.25–0.5%(학습지)','w'),('틀림 – 보톡스는 기본 치료 아님, 반복 사용 추천은 틀림(학습지)','w'),
 ('정답 – 통증유발점을 자극하므로 주사 후 주사부위 통증이 남을 수 있고 연관통 소실이 목표(학습지 복원자 추론)','w'),_T5]
X[('pain-disc',2016,'객3')]=[
 ('틀림 – 피부 병변 없음(대상포진 감별). 올해 수업: 대상포진 = 신경병성 통증의 전형(타는 듯·allodynia, STT 약 19:35–20:35)','c'),
 ('틀림 – 경부염좌는 팔 방사통·손가락 감각 소실이 없음(학습지)','w'),('틀림 – 후관절 증후군은 신경근 증상이 아님(학습지)','w'),
 ('정답 – 40대, 팔·손가락(제2·3수지) 방사통·감각 소실, 밤에 깸, Spurling 양성 = 신경근 압박(학습지)','w'),
 ('틀림 – 근근막통증은 통증유발점·연관통, 감각 소실·Spurling 양성 아님(학습지)','w')]
# 아편 유사제 부작용 – 올해 p.35
_O={'변비':('부작용 맞음 – 위장관 운동성 저하·장마비·변비(p.35), STT 약 40:52 「변비 굉장히 흔합니다」','c'),
    '구역':('부작용 맞음 – 수술 후 오심 및 구토(PONV)(p.35), STT 약 40:52 「PONV 4가지 리스크 팩터 중의 하나가 postop opioid」','c'),
    '흥분':('부작용 아님(정답) – 흥분이 아니라 진정·졸림(somnolence)(p.35)','c'),
    '가려움':('부작용 맞음 – 가려움증(특히 neuraxial administration)(p.35)','c'),
    '호흡억제':('부작용 맞음 – 호흡 억제·무호흡: 뇌간 호흡중추에 직접 작용(p.35 빨간 글씨·박스, 「가장 위험」), STT 약 41:51','c')}
X[('pain-opside',2015,'객22')]=[_O[c] for c in ['변비','구역','흥분','가려움','호흡억제']]
X[('pain-opside',2013,'객4')]=X[('pain-opside',2015,'객22')]
X[('pain-opside',2012,'객8')]=[_O[c] for c in ['변비','구역','가려움','흥분','호흡억제']]
X[('pain-opside',2011,'객27')]=X[('pain-opside',2012,'객8')]
X[('pain-opside2',2012,'객17')]=[
 ('틀림 – 설사가 아니라 변비(p.35)','c'),('틀림 – 흥분이 아니라 진정·졸림(p.35)','c'),('틀림 – 빈호흡이 아니라 호흡 억제(p.35)','c'),
 ('정답 – 수술 후 오심 및 구토(p.35)','c'),('틀림 – 빈뇨가 아니라 요저류(p.35)','c')]
# WHO 암성통증 원칙 – 올해는 p.30 3단계 사다리만
_W1=('정답 – 경구투여(by the mouth)(학습지 WHO 5원칙). 올해 수업은 3단계 사다리(p.30)와 말기 암 통증에 morphine(STT 약 39:54)만','w')
_W2=('틀림 – 식후가 아니라 규칙적 투여(by the clock)(학습지)','w')
_W3=('틀림 – 「한시적」이 아니라 지속적으로 면밀히 관찰(with attention to detail)(학습지)','w')
_W4=('틀림 – 환자 상태에 따라 용량 조절(for the individual)(학습지). 올해 p.37 「개인간의 진통제 요구량의 차이」도 같은 뜻','c')
_W5=('틀림 – 「항시 단계적」이 아니라 통증 강도에 알맞은 단계에서 시작(by the ladder). 올해 p.30 WHO 3단계 사다리(mild·moderate·severe)','c')
for _y,_n in [(2013,'객25'),(2013,'객26'),(2012,'객16')]: X[('pain-who',_y,_n)]=[_W1,_W2,_W3,_W4,_W5]
X[('pain-who',2011,'객28')]=[('틀림 – 규칙적 투여(by the clock)(학습지)','w'),('틀림 – 정맥주사가 아니라 경구투여(by the mouth)(학습지)','w'),
 ('정답 – 환자 반응을 면밀히 관찰(with attention to detail)(학습지)','w'),_W4,_W5]
# 통증 강도 척도 – 올해 p.20–24
_S={'통증일기':('틀림 – 복합적 평가 방법(학습지). 올해 강의록에 없음','w'),
    '시각통증등급':('VAS – 10 cm 선, 왼쪽 끝 통증 없음·오른쪽 끝 상상할 수 있는 최고의 통증, 뒷면 눈금으로 읽음(p.21 ★, STT 약 23:19)','c'),
    '언어통증등급':('VRS – 통증 없음·약한·중간·심한·매우 심한·최악의 통증을 말로(0·2·4·6·8·10)(p.23)','c'),
    '얼굴통증등급':('FRS – 얼굴 그림, 의사소통이 어려운 환자·인지기능저하·소아(p.24)','c'),
    '언어숫자통증등급':('NRS(숫자 통증 등급) – 0~10 숫자로 말하게 함(p.22 ★ 손글씨 「m/c」). 「언어숫자통증등급」은 학습지(손지선 강의록)의 옛 이름(verbal numeric rating scale)','c')}
_SC=['통증일기','시각통증등급','언어통증등급','얼굴통증등급','언어숫자통증등급']
def _sc(ans): return [(('정답 – ' if i+1==ans else ('틀림 – ' if not _S[c][0].startswith('틀림') else ''))+_S[c][0],_S[c][1]) for i,c in enumerate(_SC)]
X[('pain-scale',2013,'객27')]=_sc(5)
X[('pain-scale',2012,'객18')]=_sc(5)
X[('pain-vas',2011,'객30')]=_sc(2)
X[('pain-mps',2011,'객29')]=[
 ('틀림 – 보조 치료(학습지)','w'),('틀림 – 보조 치료(학습지)','w'),('틀림 – 근근막통증의 1차 치료 아님(학습지)','w'),
 ('정답 – 근근막통증 증후군에서 가장 효과적인 치료(학습지 손지선 강의록). 올해 수업에 없음','w'),('틀림 – 신장 및 분무는 주사법보다 못해 주사요법에 병행(학습지)','w')]
