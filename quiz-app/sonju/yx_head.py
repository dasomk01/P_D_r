# 야마 선지별 해설 · 두경부 손상(y_head). 태그 c=🎓올해 수업(박정수 11/27 2교시 강의록·STT) / w=📚학습지에만 / k=🧠수업 외 지식
# 척추(spine) 문항은 오영민 교수님 11/30 1교시 「경부손상」 강의록·STT로 다시 태그(c) – 강의록 p.4·8–9(인대), p.22–25(Jefferson·Gehweiler), p.30(odontoid).
_LIG=lambda ans:[(('정답 – ' if ans==i else '')+t,g) for i,(t,g) in enumerate([
  ('① apical ligament of dens(치아끝인대) – dens 끝에서 대후두공 앞쪽으로(강의록 p.5–6 「Apical ligament of dens」)','c'),
  ('② alar ligament(날개인대) – dens 양옆에서 후두과로 비스듬히(강의록 p.8 3D 그림 「AL」, STT 약 06:19)','c'),
  ('③ cruciate ligament의 superior longitudinal fibers(위세로섬유) – vertical band(강의록 p.4·9)','c'),
  ('④ cruciate ligament의 transverse ligament of atlas(환추가로인대) – dens 뒤를 가로질러 C1 lateral mass 사이(강의록 p.4·9, STT 약 07:05)','c'),
  ('⑤ cruciate ligament의 inferior longitudinal fibers(아래세로섬유) – C2 body 쪽으로(강의록 p.6·9)','c')],1)]
_G='강의록 p.17 GCS(E 1–4·V 1–5·M 1–6) · STT 약 03:01 「말의 의미를 정확히」'
X = {
('head-sp-tl',2025,'객95'):_LIG(4),
('head-sp-alar',2023,'객33'):_LIG(2),
('head-sp-alarmsk',2022,'객55'):_LIG(2),
('head-sp-atlas',2025,'객96'):[
  ('Jefferson I은 한쪽 arch만(single arch), Gehweiler I은 anterior arch 단독 – 이 환자는 앞뒤 arch 모두(강의록 p.22·25)','c'),
  ('Jefferson II는 맞지만 Gehweiler II는 posterior arch 단독 골절(강의록 p.25)','c'),
  ('정답 – 앞뒤 arch 동시 골절 = Jefferson II·Gehweiler III(강의록 p.25 Table 2; 유합술 → 횡인대 손상 IIIb, p.23)','c'),
  ('Gehweiler IV는 lateral mass 골절(강의록 p.25) – 이 경우와 다름','c'),
  ('Jefferson III는 lateral mass 위주(p.22) – p.25 그림 설명의 잘못된 표기(교수님 인정)','c')],
('head-sp-odont',2023,'객32'):[
  ('Type I은 dens 끝(apex) 골절 – 사진은 base 골절, C1–C2 유합 아님(강의록 p.30)','c'),
  ('정답 – base 골절(Type II) + 수술 후 사진의 전방 나사못(transverse ligament intact일 때, 강의록 p.30·STT 약 31:36)','c'),
  ('Type II는 맞지만 수술 후 사진은 C1–C2 screw fixation이 아님(C1–C2는 TAL rupture일 때, STT 약 32:33)','c'),
  ('Type III은 C2 body 골절(강의록 p.30)','c'),
  ('Type III은 C2 body 골절, 수술도 다름(대부분 halo vest, STT 약 31:36)','c')],
('head-gcs',2023,'객29'):[
  ('부를 때 뜬 것은 E3, 회피는 M4 – E2·V3 모두 틀림','c'),
  ('E·V·M 모두 하나씩 틀림','c'),
  ('지남력 없는 대답 = confused(V4), withdrawal = M4','c'),
  ('정답 – 부르면 개안 3 + 지남력 저하(confused) 4 + 회피 4 = 11점('+_G+')','c'),
  ('자발 개안이 아님(E3), 회피는 M4','c')],
('head-gcs',2022,'객20'):[
  ('정답 – 통증에 개안 2 + 알아들을 수 없는 소리 2 + 회피 4 = 8점('+_G+')','c'),
  ('신음은 V2, 회피는 M4','c'),
  ('부르는 소리에 못 뜨면 E3가 아님','c'),
  ('E·V·M 모두 틀림','c'),
  ('자발 개안 아님, 회피는 M4(국소화가 M5)','c')],
('head-gcs',2018,'객18'):[
  ('3점은 모든 반응 없음(최저점)','c'),
  ('정답 – E2 + V2(끙끙거림) + M4(피함) = 8점, severe 경계('+_G+')','c'),
  ('2점 더 많음 – V·M 과대평가','c'),
  ('mild(13–15) 범위 – 과대평가','c'),
  ('15점은 alert(최고점)','c')],
('head-gcs',2017,'객19'):[
  ('3점은 최저점','c'),
  ('합이 맞지 않음','c'),
  ('V를 2, M을 4로 낮게 잡은 값','c'),
  ('정답 – 자발 개안 4 + 엉뚱한 대답(confused) 4 + 손으로 만짐(localize) 5 = 13점('+_G+')','c'),
  ('15점은 지남력 정상·명령 따름','c')],
('head-edh',2021,'객35'):[
  ('뇌실질 안의 불규칙한 혈종 – 두개골 바로 안쪽 렌즈형이 아님(강의록 p.59)','c'),
  ('SDH는 초승달형(crescent) – 사진은 렌즈형(강의록 p.58)','c'),
  ('정답 – 두개골 안쪽의 렌즈형(biconvex) 고음영 = EDH(강의록 p.51·58, STT 약 07:36)','c'),
  ('SAH는 고랑·수조를 따라가는 얇은 출혈','k'),
  ('CCF는 박동성 안구돌출·잡음·결막부종(강의록 p.68) – 이런 CT 소견 아님','c')],
('head-sdh',2021,'객36'):[
  ('광범위 급성 SDH + 동공 부동(7/3 mm) + GCS 6 → 관찰 대상 아님(강의록 p.58 수술 적응증)','c'),
  ('코일 색전술은 동맥류 치료','k'),
  ('두개골 성형술은 감압술 뒤 뼈를 되돌리는 수술','k'),
  ('정답 – 두께 ≥10 mm·MLS ≥5 mm, GCS ≤8 + 동공 이상 → 개두술·혈종 제거(강의록 p.58, STT 약 08:32)','c'),
  ('VP shunt는 수두증 치료','k')],
('head-sdh',2020,'객10'):[
  ('뇌내출혈은 두개골에 붙지 않고 뇌실질 안에(강의록 p.59)','c'),
  ('EDH는 렌즈형(강의록 p.58)','c'),
  ('정답 – 초승달형(crescent) = SDH(강의록 p.54·58)','c'),
  ('복원 실패 선지','w'),
  ('복원 실패 선지','w')],
('head-ivh',2018,'객19'):[
  ('EDH는 빨리 수술하면 예후 좋은 편','k'),
  ('외상성 SAH – 뇌실내출혈보다 예후 나음','w'),
  ('정답 – 외상성 IVH는 중증 TBI의 드문 병변, 「예후가 좋지 않음」(강의록 p.59)','c'),
  ('뇌좌상 – 국소 손상','w'),
  ('뇌진탕 – 구조 변화 없는 일과성 기능 부전, 예후 좋음(강의록 p.31)','c')],
('head-mech',2017,'객20'):[
  ('전위(translation)만으로는 회전 성분 없음','w'),
  ('회전 단독보다 전위+회전 동시(각가속도)','w'),
  ('정답 – shaken baby: 접촉 없이 가속·감속·회전(각가속도) 관성 손상(강의록 p.6·8 「가속·감속·회전 성분이 중증 TBI의 핵심」)','c'),
  ('충돌(impact)은 접촉 + 관성 – 흔들기엔 접촉 없음(강의록 p.7)','c'),
  ('충동(impulse)은 관성만 있는 「기전 분류」 – 문제는 관성의 종류를 물음','w')],
('head-diffuse',2017,'객21'):[
  ('선상 골절 – 두개골 국소 손상(강의록 p.29·38)','c'),
  ('분쇄 골절 – 국소 손상','c'),
  ('경막하 출혈 – 국소성 두개강내 종괴병소(강의록 p.29)','c'),
  ('뇌좌상 – 국소성 손상(강의록 p.29)','c'),
  ('정답 – 미만성: 뇌진탕·DAI(강의록 p.29·31)','c')],
}
