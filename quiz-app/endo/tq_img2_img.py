# 12/28 1–2교시 황승배 「내분비질환의 영상소견」 – 📷 사진 티야(사용자 12/26: 「김경민·황승배·임석태 … 영상교수님들은 티야에 모든 사진 다 볼 수 있게 문제로」).
# 강의록(Somed PDF, 사용자 필기 포함) 150 dpi 쪽 이미지에서 영상만 잘라 img/tp-img2-*.jpg 로 넣음 – 슬라이드 제목·캡션·사용자 필기처럼 답이 보이는 글자는 지움(진단에 필요한 화살표는 남김).
#   자르기 스크립트·좌표: scratchpad crop_img2.py(60 dpi 쪽 좌표 ×2.5). 그림 연결 yimg_img2_img.py, 영역(티야) area_img2_img.py.
# 다룬 쪽: p.4(머리인두종 CT) · 9(후엽 bright spot·신생아 생리적 고신호) · 10(중추성 요붕증) · 11(나이별 크기) · 12(빈 안장) · 14(정상 dynamic) · 17(미세선종 dynamic)
#   · 18(프로락틴종) · 19(ACTH 미세선종·IPSS) · 20(거대선종 snowman) · 21(낭성 변화·출혈) · 22(접형동·해면정맥동 침범) · 23(뇌하수체졸중) · 24·25(라트케 낭종) · 26(우연종)
#   · 28(LCH·종자세포종·뇌하수체염) · 33(혈류 증가) · 36(에코) · 37(해면 모양) · 38(nonparallel) · 39(불규칙 경계) · 40(미세석회화) · 41(악성 결절 PTC) · 42(역형성암)
#   · 46(갑상선 밖 침범·림프절 전이) · 48(그레이브스) · 49·50·51(갑상선염) · 52(아급성 갑상선염) · 57(부갑상선 선종) · 58(부갑상선 암) · 59(부갑상선 낭종).
# 뺀 사진: p.5·7·8·13 해부 그림/정상 MRI, p.30–32 정상 갑상선 기법·구조(질환 아님), p.27 stalk 두 장(정상 굵기 예시인지 두꺼워진 예인지 슬라이드·STT로 확정 못 함),
#   p.24 오른쪽 위 조직 사진(라트케 병리), p.26 왼쪽(= p.24 라트케 사진과 같은 영상), p.55 기법 예시(= p.57 선종과 같은 계열), p.62·63 퀴즈 영상(형성평가 fh-img2-2·3).
# 정답은 항상 1번 자리(빌드가 섞음). 선지별 해설 = 그 질환의 「영상에서 구별되는 소견」.
L = '강의록'
S = 'STT 12/28 1–2교시(황승배)'
def E(p, t=None):
    return L + ' p.' + p + (' · ' + S + ' 약 ' + t if t else '')

# 질환별 (선지 이름, 영상에서 구별되는 소견)
D = {
 # 뇌하수체
 'cranio':('머리인두종(craniopharyngioma)', '머리인두종: 젊은 나이에 sella 근처 덩이 + 석회화 – 석회화는 CT에서 잘 보임(p.4 필기·STT 01:40–02:43).'),
 'bs':   ('정상 후엽 bright spot(posterior pituitary bright spot)', '정상 후엽 bright spot: T1 sagittal에서 후엽만 작게 밝음 – 신경분비 소포의 인지질(p.9).'),
 'phys': ('생리적 T1 고신호(physiologic T1 hyperintensity)', '생리적 T1 고신호: 신생아·임신·수유 중 뇌하수체 「전체」가 T1에서 밝음 – 단백질 성분(p.9).'),
 'cdi':  ('중추성 요붕증(central diabetes insipidus)', '중추성 요붕증: T1에서 후엽 bright spot이 안 보임(95%) – 다음·다뇨·ADH 저하와 함께 해석(p.10).'),
 'es':   ('빈 안장 증후군(empty sella syndrome)', '빈 안장: 안장 안이 CSF로 차 있고 뇌하수체는 바닥에 얇게 눌림, stalk은 보임 – 증상 없는 정상 변이(p.12).'),
 'micro':('뇌하수체 미세선종(microadenoma)', '미세선종: 1 cm 미만, dynamic 조영 초기에 밝은 정상 샘 안의 덜 조영된 어두운 결손(p.17–18).'),
 'acth': ('ACTH 분비 미세선종(ACTH-secreting microadenoma)', 'ACTH 미세선종: 쿠싱 증상이 일찍 나와 작을 때 발견 → MRI에서 안 보이는 경우 30–50%, IPSS로 위치 확인(p.19).'),
 'macro':('뇌하수체 거대선종(macroadenoma)', '거대선종: 1 cm 넘는 덩이, 위로 자라 diaphragma sellae에 눌린 눈사람(snowman) 모양, 시신경 교차 압박(p.20).'),
 'cyst': ('거대선종의 낭성 변화·괴사(cystic change/necrosis)', '낭성 변화·괴사: 선종 안에 T2에서 물처럼 밝고 조영 안 되는 부분(p.21 왼쪽).'),
 'hem':  ('거대선종 안 출혈(hemorrhage)', '선종 안 출혈: T1·T2에서 여러 신호가 섞임(액체층) – 헤모글로빈 상태에 따라 다름(p.21 오른쪽).'),
 'sph':  ('접형동 침범(sphenoid sinus invasion)', '접형동 침범: 선종이 안장 바닥 아래 접형동으로 내려감 – 경접형동 수술(TSA)로 제거 가능(p.22 왼쪽).'),
 'cav':  ('해면정맥동 침범(cavernous sinus invasion)', '해면정맥동 침범: 선종이 옆 해면정맥동(내경동맥 주변)까지 들어감 – 수술로 다 제거 못 함(p.22 오른쪽).'),
 'apo':  ('뇌하수체졸중(pituitary apoplexy)', '뇌하수체졸중: 갑작스런 두통·시야장애 + 선종 안 출혈·경색 – T2 불균질, 조영 전 T1·CT에서 출혈 의심(p.23).'),
 'rcc':  ('라트케 낭종(Rathke\'s cleft cyst)', '라트케 낭종: 전엽·후엽 사이 정중선 낭종, 조영 안 됨, T2 저신호 낭내 결절(intracystic nodule), T1은 저·고신호 반반(p.24–25).'),
 'incid':('뇌하수체 우연종(incidentaloma) – 작은 낭종', '우연종: 다른 이유로 찍은 MRI에서 우연히 보인 조영 안 되는 작은 낭종 – 증상의 원인이 아님(p.26).'),
 'lch':  ('랑게르한스세포 조직구증(Langerhans cell histiocytosis)', 'LCH: pituitary stalk이 덩이처럼 두꺼워짐 – stalk 침범 질환, 영상은 비특이적이라 임상으로 감별(p.27–28).'),
 'germ': ('종자세포종(germinoma)', '종자세포종: stalk 덩이 – stalk 침범 질환, 영상은 비특이적(p.27–28).'),
 'hyp':  ('뇌하수체염(hypophysitis)', '뇌하수체염: stalk이 살짝~많이 두꺼워지고 샘과 stalk을 함께 침범 – stalk 침범 질환(p.27–28).'),
 # 갑상선
 'graves':('그레이브스병 – 미만성 갑상선종(diffuse goiter)', '그레이브스병: 에코는 정상과 비슷, 갑상선이 전체적으로 커지고(협부 두꺼움) 도플러 혈류가 많이 증가(p.48).'),
 'thy':  ('갑상선염(thyroiditis)', '갑상선염: 실질 에코가 거칠거나(coarse) 불균질(heterogeneous) – 다초점 저에코·스위스 치즈 등, 종류는 초음파로 구별 못 함(p.49–51).'),
 'sub':  ('아급성 갑상선염(subacute thyroiditis)', '아급성 갑상선염: 상기도 감염 뒤 압통·ESR↑ + 한쪽/양쪽 엽에 경계 불분명한 지도 모양 저에코(p.52).'),
 'ptc':  ('갑상선 유두암(papillary thyroid carcinoma)', '유두암(악성 결절): 저에코 고형 + nonparallel(taller than wide)·불규칙 경계·석회화 중 하나 이상(p.41).'),
 'atc':  ('역형성 갑상선암(anaplastic thyroid carcinoma)', '역형성암: 노인, 크고 주변을 침윤하는 공격적 종괴, 림프절·원격 전이가 일찍 옴(p.42).'),
 'spong':('해면 모양 결절(spongiform nodule)', '해면 모양 결절: 작은 낭이 벌집처럼 모인 결절 – 거의 양성(K-TIRADS 2)(p.37·43).'),
 'tcyst':('갑상선 낭종(thyroid cyst)', '갑상선 낭종: 속이 까만 무에코 – 양성(K-TIRADS 2), 흡인액 PTH는 높지 않음(p.37·43·60).'),
 # 부갑상선
 'pta':  ('부갑상선 선종(parathyroid adenoma)', '부갑상선 선종: 갑상선 뒤 저에코 타원형 경계 좋은 고형 결절, 혈류 많음(polar vessel), MIBI 섭취 – 일차성 HPT(p.56–57).'),
 'ptca': ('부갑상선 암(parathyroid carcinoma)', '부갑상선 암: 선종과 비슷(크고 경계 불분명, 전이) – 매우 드물고 영상으로 구별 못 함(p.56·58).'),
 'ptcy': ('부갑상선 낭종(parathyroid cyst)', '부갑상선 낭종: 아래쪽 극 단순 낭종, 대부분 비기능성(Ca·PTH 정상), FNA 흡인액 PTH↑로 확인(p.59–60).'),
 'lnm':  ('경부 림프절 전이(lymph node metastasis)', '림프절 전이: 갑상선 밖 경부 림프절이 커짐 – 갑상선암 병기 결정에서 초음파·CT로 확인(p.46).'),
}

def C(k, stem, keys, basis, ok, src):
    """keys[0] = 정답. 선지 = D 이름, 선지별 해설: 정답은 '정답 – '+ok, 나머지는 그 질환의 영상 소견."""
    ch = [D[x][0] for x in keys]
    exps = ['정답 – ' + ok] + ['✖ ' + D[x][1] for x in keys[1:]]
    return ('티야', k, stem, ch, 1, basis, exps, src)

def M(k, stem, ch, basis, exps, src):
    """선지가 질환 이름이 아닌 카드(소견·처치). ch[0]·exps[0] = 정답."""
    return ('티야', k, stem, ch, 1, basis, exps, src)

TQ = {'q40_img2': [
# ══ 뇌하수체 ══
C('tp-img2-01', '📷 젊은 환자의 뇌 CT다(화살표). sella 근처 덩이에서 이렇게 밝게 보이는 소견이 있을 때 가장 먼저 생각할 질환은?',
  ['cranio','macro','rcc','apo','germ'],
  '머리인두종(craniopharyngioma)을 생각한다 – 젊은 나이에 sella 근처 덩이가 석회화를 보이는 경우다. 석회화는 MRI에서 잘 안 보이고 CT에서 잘 보인다.\n'
  '📷 영상 소견: CT에서 sella·안장 위 쪽에 뼈처럼 하얀 석회화(calcification, 화살표)가 덩이 안에 보임.\n'
  '강의록 p.4: 2. CT – Calcification 진단에 도움(필기 「sella 근처에 젊은 나이 석회화 – craniopharyngioma」).\n'
  '교수님(STT 약 01:40–02:43): CT의 좋은 점 한 가지는 석회화로, MR에서는 석회화가 잘 안 보인다. 젊은 나이에 sella 근처에 석회화된 덩이가 있는 환자다.',
  '영상 소견: 젊은 환자의 sella 근처 덩이 + CT 석회화.', E('4','01:40–02:43')),
M('tp-img2-02', '📷 정상 성인의 sagittal T1 강조영상이다. 노란 화살표가 가리키는 밝은 점의 이름과 이유로 옳은 것은?',
  ['후엽 bright spot – 소포의 인지질','전엽 출혈 – 메트헤모글로빈 신호','라트케 낭종 – T2 저신호 낭내 결절','미세선종 – 조영이 늦은 결손','석회화 – 머리인두종의 칼슘'],
  '정상 후엽 bright spot(posterior pituitary bright spot)이다 – ADH·oxytocin 신경분비 소포의 인지질과 pituicyte의 지질 때문에 T1에서 지방처럼 밝다.\n'
  '📷 영상 소견: 안장 안 뇌하수체의 뒤쪽(후엽)만 작고 동그랗게 밝음(T1 high signal), 앞쪽 전엽은 회색.\n'
  '강의록 p.9 ★: Posterior pituitary bright spot – phospholipids in neurosecretory vesicle, lipoid material in lysosome of pituicyte(필기 「후엽이 high signal 무조건 외우라고 함」).\n'
  '교수님(STT 약 05:04–06:01): 후엽을 구성하는 oxytocin·ADH에 지질이 많아 T1에서 밝게 보인다.',
  ['정답 – 영상 소견: 후엽만 작게 밝음 = 정상 bright spot(p.9).',
   '✖ 출혈(뇌하수체졸중)은 갑작스런 두통과 함께 덩이가 불균질(p.23).',
   '✖ 라트케 낭종은 전엽·후엽 사이 낭종, 결절은 T2 저신호(p.24).',
   '✖ 미세선종은 dynamic 조영에서 덜 조영된 결손(p.17).',
   '✖ 석회화는 CT에서 보는 머리인두종 소견(p.4).'],
  E('9','05:04–06:01')),
C('tp-img2-03', '📷 생후 신생아의 sagittal T1 강조영상이다(화살표 – 뇌하수체 전체가 밝음). 가장 알맞은 해석은?',
  ['phys','apo','rcc','hem','cdi'],
  '생리적 T1 고신호(physiologic T1 hyperintensity)다 – 신생아·임신·수유 중에는 호르몬 분비가 왕성해 단백질 성분 때문에 뇌하수체 전체가 T1에서 밝다.\n'
  '📷 영상 소견: 후엽만이 아니라 뇌하수체 전체(전엽 포함)가 T1에서 하얗게 밝음.\n'
  '강의록 p.9 ★: Physiologic T1 hyperintensity – 신생아, 임신, 수유중 · pituitary hyperactivity → high protein.\n'
  '교수님(STT 약 06:01): 신생아 시기나 임신·수유 중에는 뇌하수체 전체가 T1에서 밝게 보일 수 있다 – 호르몬의 단백질 성분 때문이다. 「이것도 중요합니다」.',
  '영상 소견: 신생아의 뇌하수체 전체 T1 고신호 = 정상(생리적).', E('9','06:01')),
C('tp-img2-04', '📷 25세 여자가 다음·다뇨로 왔고 ADH가 낮았다(1.9). 조영 전 sagittal T1 강조영상이다(빨간 화살표 – 후엽 자리). 진단은?',
  ['cdi','es','micro','rcc','phys'],
  '중추성 요붕증(central diabetes insipidus)이다 – T1에서 정상 후엽 bright spot이 보이지 않는다.\n'
  '📷 영상 소견: 화살표가 가리키는 안장 뒤쪽(후엽 자리)에 밝은 점(bright spot)이 없음. 덩이·낭종 없음.\n'
  '강의록 p.10 ★: Posterior pituitary bright spot이 보이지 않는 경우 – Common(95%) in Central DI, Up to 20% in normal imaging · 25-year-old woman, Central DI(ADH 1.9↓, polyuria, polydipsia).\n'
  '교수님(STT 약 06:52): 요붕증 증상·검사가 있는데 bright spot이 안 보이면 요붕증 소견으로, 증상 없는 정상인이면 정상의 약 20%로 해석한다.',
  '영상 소견: 후엽 bright spot 소실 + 다음·다뇨·ADH 저하.', E('10','06:01–06:52')),
M('tp-img2-05', '📷 세 사람의 coronal T1 강조영상이다(왼쪽부터 A·B·C). B처럼 뇌하수체 윗면이 볼록하게 올라온 소견이 정상일 수 있는 경우는?',
  ['사춘기·젊은 여성·임신/수유 중','노인','사춘기 이전 소아','중추성 요붕증 환자','빈 안장 증후군 환자'],
  '사춘기·젊은 여성·임신/수유 중에는 뇌하수체가 생리적으로 커져 윗면이 볼록할 수 있다. 젊은 성인(A)은 윗면이 평평하거나 살짝 올라온 정도, 노인(C)은 작아진다(위축).\n'
  '📷 영상 소견: A – 윗면이 평평(flat). B – 윗면이 위로 볼록하게 올라옴. C – 뇌하수체가 얇고 작음(나이에 따른 감소).\n'
  '강의록 p.11: 젊은 성인 8 mm(flat upper border) · 사춘기 이전 소아 6 mm · 사춘기·젊은 여성 10 mm · 임신·수유 중 12 mm · 나이가 들수록 감소 · Young adult / Puberty / Old age.\n'
  '교수님(STT 약 07:50): 수치를 외울 필요는 없고, 윗면이 평평하거나 살짝 올라온 정도보다 많이 올라오면 커진 것이니 주의 깊게 본다. 사춘기·임신·수유 중에는 커진다.',
  ['정답 – 영상 소견: 볼록한 윗면 = 사춘기(Puberty) 생리적 비대(p.11).',
   '✖ 노인은 크기가 감소(C)(p.11).',
   '✖ 사춘기 이전 소아는 6 mm로 작음(p.11).',
   '✖ 요붕증은 크기가 아니라 후엽 bright spot 소실(p.10).',
   '✖ 빈 안장은 뇌하수체가 바닥에 눌려 납작(p.12).'],
  E('11','07:50')),
C('tp-img2-06', '📷 증상이 없고 호르몬 검사가 정상인 사람의 coronal·sagittal 조영 T1 MRI다. 진단은?',
  ['es','rcc','cdi','macro','apo'],
  '빈 안장 증후군(empty sella syndrome)이다 – diaphragma sellae 결손으로 CSF가 안장 안을 채우고 뇌하수체는 바닥에 얇게 눌렸다. 증상이 없으면 정상 변이로 기능저하증으로 판단하면 안 된다.\n'
  '📷 영상 소견: 안장(sella)이 커져 있고 안이 CSF처럼 까맣게 차 있음. stalk은 가운데로 내려오고 뇌하수체는 바닥에 얇게 깔림. 덩이 없음.\n'
  '강의록 p.12: Empty sella syndrome – 5–10% of brain MR scans · Primary: normal variant, asymptomatic(필기 「sella turcica 커져 있음」 「저하증이라고 판단하면 안 된다는 거임」).\n'
  '교수님(STT 약 08:43–09:33): stalk이 보이고 내부는 CSF로 차 있다. 증상이 없고 검사도 정상이므로 위축이나 기능저하증으로 판단하면 안 된다.',
  '영상 소견: CSF로 찬 큰 안장 + 바닥에 얇게 눌린 뇌하수체, stalk 보임.', E('12','07:50–09:33')),
M('tp-img2-07', '📷 정상 뇌하수체의 dynamic 조영 MRI 연속 영상이다(왼쪽→오른쪽으로 시간 경과). 흰 화살표 쪽이 먼저 밝아진다. 가장 먼저 조영되는 부위와 이유는?',
  ['후엽·stalk – 동맥으로 직접 공급받음','전엽 – 문맥계로 혈류를 먼저 받음','전엽 – BBB가 있어 조영이 빠름','후엽 – 문맥계로 혈류를 늦게 받음','전엽·후엽이 동시에 똑같이 조영'],
  '후엽과 stalk이 먼저(빠르고 가파르게) 조영된다 – 동맥 공급이기 때문이다. 전엽은 stalk을 거친 문맥계로 받아 늦게 조영된다.\n'
  '📷 영상 소견: 첫 영상부터 뒤쪽(후엽)·stalk이 먼저 하얘지고, 시간이 지나며 앞쪽(전엽)이 점점 조영됨.\n'
  '강의록 p.14: Posterior lobe & stalk – arterial supply, early & steep enhancement · Anterior lobe – hypophyseal portal venous system, later enhancement(필기 「먼저 후엽이 하얘짐 … 시간 흐르면서 전엽」) · p.13 superior hypophyseal a.: stalk, inferior hypophyseal a.: posterior lobe.\n'
  '교수님(STT 약 10:32–11:26): 전엽은 portal system으로 혈류를 받아 시간상 늦게 받으니, 조영제를 주고 연속으로 찍으면 먼저 후엽이 조영된다.',
  ['정답 – 영상 소견: 후엽·stalk이 먼저 하얘짐(p.14).',
   '✖ 전엽은 문맥계라 늦게(later enhancement)(p.14).',
   '✖ 뇌하수체는 BBB가 없어 강하게 조영(p.13).',
   '✖ 후엽은 동맥 공급(p.13).',
   '✖ 시간 차가 있음 – 이 차이로 미세선종을 찾음(p.14·17).'],
  E('13–14','09:33–11:26')),
C('tp-img2-08', '📷 43세 여자가 이차성 무월경으로 왔고 prolactin이 101.6 ng/ml였다. dynamic 조영 coronal MRI 연속 영상이다(빨간 화살표). 진단은?',
  ['micro','macro','rcc','apo','es'],
  '뇌하수체 미세선종(microadenoma, 프로락틴종)이다 – 정상 샘보다 천천히 조영돼 조영 초기에 어두운 결손으로 보인다.\n'
  '📷 영상 소견: 조영 전에는 구별 안 됨 → 30·70초 영상에서 밝게 조영된 정상 샘 안에 덜 조영된 작은 어두운 부분(화살표) → 시간이 지나며(110·150초) 차이가 줄어듦. 1 cm 미만.\n'
  '강의록 p.17 ★: 20–30% of microadenomas seen only with dynamic study · adenoma enhances more slowly than adjacent normal pituitary gland · 대조도 최대 → 60 seconds · 43/F, secondary amenorrhea, prolactin = 101.6 ng/ml.\n'
  '교수님(STT 약 12:20–13:19): 작은 미세선종을 찾으려면 반드시 dynamic 조영을 해야 한다. 정상 샘이 먼저 조영되고 선종은 천천히 조영된다.',
  '영상 소견: dynamic 초기에 정상 샘 안의 덜 조영된 작은 결손.', E('17','12:20–13:19')),
M('tp-img2-09', '📷 1년 전부터 유즙분비가 많은 30세 여자(prolactin 33.3 ng/ml)의 MRI다(위 T2, 아래 조영 전·조영 초기·후기 – 빨간 화살표). 종양이 가장 잘 구별되는 시기는?',
  ['조영 초기 – 정상 샘은 밝고 종양은 덜 조영','조영 전 – 종양이 가장 밝음','후기 – 종양만 강하게 조영','후기 – 종양과 샘이 똑같이 조영','T2 – 종양이 물처럼 가장 밝음'],
  '조영 초기(early phase)에 가장 잘 구별된다 – 정상 샘은 조영되고 프로락틴종(미세선종)은 아직 덜 조영돼 어둡게 보인다. 후기에는 종양도 조영돼 경계가 모호해진다.\n'
  '📷 영상 소견: Early phase – 밝은 정상 샘 안에 화살표 부위가 상대적으로 어두움. Late phase – 화살표 부위도 조영돼 주변과 차이가 줄어듦.\n'
  '강의록 p.18 ★: Prolactinoma – 30세 여자, 1년 전부터 유즙분비 과다, Prolactin 33.3 ng/ml(N 2.7–19.7) · T2WI · Precontrast / Early phase / Late phase(필기 「종양하고 gland」).\n'
  '교수님(STT 약 14:13–15:06): late phase보다 early phase가 정상 gland와 종양을 구별해 보이는 시간이다. 시간이 많이 지나면 종양도 조영돼 구분이 모호할 수 있다.',
  ['정답 – 영상 소견: early phase에서 덜 조영된 종양(p.18).',
   '✖ 조영 전에는 구분 어려움(STT 13:19).',
   '✖ 종양은 정상 샘보다 천천히 조영(p.17).',
   '✖ 그래서 후기엔 구분이 모호(STT 15:06) – 「가장 잘」 아님.',
   '✖ 강의록은 조영 시기 차이로 구별(p.17–18).'],
  E('18','14:13–15:06')),
M('tp-img2-10', '📷 42세 여자가 쿠싱 증후군으로 왔고 cortisol·ACTH가 올라 있었다. 왼쪽은 조영 후 coronal T1(파란 화살표), 오른쪽은 시행한 시술 영상이다. 옳은 것은?',
  ['MRI에서 안 보여 하추체정맥동 채혈(IPSS)로 위치 확인','MRI에서 큰 선종이 보여 바로 경접형동 수술','부신 정맥 채혈로 부신 종양의 위치를 찾음','뇌혈관 조영술로 뇌동맥류를 확인함','정상 소견이므로 수술 없이 경과 관찰'],
  'ACTH 분비 미세선종은 30–50%가 MRI에서 안 보여, 양측 하추체정맥동 채혈(IPSS)로 ACTH가 높은 쪽(이 증례는 오른쪽 >> 왼쪽)을 찾아 그 부분만 수술한다.\n'
  '📷 영상 소견: 왼쪽 조영 T1 – 파란 화살표 자리(줄기 오른쪽 위)가 주변보다 살짝 덜 조영돼 보이긴 해도, 확실한 덩이라고 할 만큼 뚜렷하지 않아 – 강의록은 이 증례를 「MR에서 보이지 않음」으로 정리(✍️ 필기 아니고 슬라이드에 원래 인쇄된 문구 – 옆 「Bilateral inferior petrosal sinus sampling」과 같은 글꼴·크기, 파란 작은 글씨 「2nd m/c」「초기부터 쿠싱 보일 수 잇음」만 필기). 그래서 위치를 정맥 채혈로 찾아. 오른쪽 – 양쪽 하추체정맥동에 catheter를 넣고 조영한 정맥 채혈 영상.\n'
  '강의록 p.19 ★: ACTH-secreting microadenoma(2nd m/c) – 42세 여자, Cushing syndrome, elevated cortisol & ACTH · MR에서 보이지 않음 · Bilateral inferior petrosal sinus sampling → ACTH level: Rt >> Lt · often occult(30–50%) due to early symptoms.\n'
  '교수님(STT 약 15:06–16:03): ACTH 선종은 초기부터 증상이 나와 작을 때 발견돼 MRI에서 못 찾는 경우가 많다. 치료약이 없어 무조건 수술해야 하는데 위치를 몰라 양쪽 정맥동에 catheter를 넣어 ACTH가 나오는 쪽을 보고 들어간다.',
  ['정답 – 영상 소견: MR에서 안 보임 + IPSS(p.19).',
   '✖ 큰 덩이 없음 – 그래서 정맥 채혈(p.19).',
   '✖ 정맥동(뇌하수체) 채혈 – ACTH 의존성 쿠싱(p.19).',
   '✖ 정맥 채혈 영상(Bilateral inferior petrosal sinus sampling)(p.19).',
   '✖ 수술이 치료(STT 16:03).'],
  E('19','15:06–16:03')),
C('tp-img2-11', '📷 두통과 시야장애(양측 이측 반맹)로 온 환자의 MRI다(왼쪽 T2·T1 coronal, 오른쪽 조영 후 sagittal·coronal). 진단은?',
  ['macro','micro','rcc','apo','cranio'],
  '뇌하수체 거대선종(macroadenoma)이다 – 1 cm 넘는 덩이가 위로 자라다 diaphragma sellae에 눌려 눈사람(snowman) 모양이 되고, 시신경 교차를 눌러 이측 반맹을 일으킨다.\n'
  '📷 영상 소견: 안장에서 위로 솟은 큰 덩이, 가운데 허리가 잘록한 8자(눈사람) 모양. 조영 후 고르게 조영. 아래 접형동 쪽으로는 거의 안 자람.\n'
  '강의록 p.20 ★: Non-functioning adenoma가 많다 · "Snowman" or "figure of eight" appearance · 종괴 효과에 의한 두통, 시야장애(bitemporal hemianopsia) 유발.\n'
  '교수님(STT 약 16:58–17:50): 이렇게 커질 때까지 몰랐다는 건 호르몬을 안 낼 가능성이 높다는 것이고 mass effect로 온다. 위에 diaphragma sellae가 덮어 주로 위로 자란다.',
  '영상 소견: 1 cm 넘는 눈사람 모양 덩이(diaphragma에 잘록).', E('20','16:58–17:50')),
C('tp-img2-12', '📷 뇌하수체 거대선종 환자의 MRI다(왼쪽 coronal T2 – 흰 화살표, 오른쪽 sagittal 조영 후 T1 – 빨간 화살표). 화살표 부위의 소견은?',
  ['cyst','hem','rcc','apo','es'],
  '거대선종의 낭성 변화·괴사(cystic change/necrosis)다 – T2에서 물처럼 밝고 조영되지 않는 부분이다(15–20%).\n'
  '📷 영상 소견: 왼쪽 T2 – 덩이 안에 물처럼 밝은 부분(흰 화살표). 오른쪽 조영 T1 – 둥근 덩이 안쪽이 까맣게 조영 안 되고 테두리만 조영(빨간 화살표).\n'
  '강의록 p.21: 낭성변화 또는 괴사(15–20%) / 출혈(10%) · T2WI·Postcontrast T1WI = 낭성 변화.\n'
  '교수님(STT 약 17:50): 선종이 커질수록 내부에 낭성 변화나 괴사가 생기는데, T2에서 시그널이 물처럼 높거나 조영이 안 되는 부위로 안다.',
  '영상 소견: 선종 안 T2 고신호·조영 안 되는 부분.', E('21','17:50')),
C('tp-img2-13', '📷 뇌하수체 거대선종 환자의 sagittal MRI다(왼쪽 T1, 오른쪽 T2 – 빨간 화살표). 덩이 안에 위아래로 다른 신호가 섞여 보인다. 화살표 부위의 소견은?',
  ['hem','cyst','rcc','es','micro'],
  '거대선종 안 출혈(hemorrhage)이다 – 헤모글로빈 상태에 따라 T1·T2에서 여러 신호가 섞여(액체층) 보인다(10%).\n'
  '📷 영상 소견: 왼쪽 T1 – 덩이 안에 밝은 부분과 어두운 부분이 섞임. 오른쪽 T2 – 위는 아주 밝고 아래는 어두운 층(액체층, fluid level)으로 나뉨.\n'
  '강의록 p.21: 출혈(10%) · T1WI·T2WI(필기 「섞여 있으면은 출혈이 동반된」).\n'
  '교수님(STT 약 18:35): 출혈은 헤모글로빈 상태에 따라 T1·T2에서 여러 시그널이 섞여 있다.',
  '영상 소견: T1·T2에서 신호가 섞임(액체층) = 출혈.', E('21','18:35')),
C('tp-img2-14', '📷 뇌하수체 거대선종 환자의 조영 후 sagittal T1이다(빨간 화살표 – 덩이 아래쪽). 화살표가 보여 주는 소견은?',
  ['sph','cav','apo','rcc','es'],
  '접형동 침범(sphenoid sinus invasion)이다 – 선종이 안장 바닥 아래 접형동으로 내려갔다. 이 쪽은 경접형동 수술(TSA)로 잘 제거된다.\n'
  '📷 영상 소견: 큰 조영 덩이가 안장 바닥을 넘어 앞아래 접형동 공간으로 내려옴(화살표).\n'
  '강의록 p.22: 주변 구조물 침범 – sphenoid sinus, cavernous sinus → Invasive pituitary adenoma(up to 35%) · Sphenoid sinus invasion.\n'
  '교수님(STT 약 19:31): 요즘은 코를 통해 접형동으로 들어가 종양을 제거하는 TSA를 해서 접형동 쪽 종양은 쉽게 제거된다.',
  '영상 소견: 덩이가 아래 접형동으로 내려감.', E('22','18:35–19:31')),
C('tp-img2-15', '📷 뇌하수체 거대선종 환자의 조영 후 coronal T1이다(빨간 화살표 – 덩이 옆쪽). 수술 전 영상에서 반드시 확인해야 하는 이 소견은?',
  ['cav','sph','apo','rcc','hyp'],
  '해면정맥동 침범(cavernous sinus invasion)이다 – 선종이 옆 해면정맥동까지 들어가 수술로 다 제거할 수 없으므로 영상에서 반드시 침범 여부를 본다.\n'
  '📷 영상 소견: 덩이가 옆으로 퍼져 뇌하수체 옆 해면정맥동(내경동맥 주변)을 감쌈(화살표).\n'
  '강의록 p.22: Cavernous sinus invasion(필기 「이러면 수술을 못 해」).\n'
  '교수님(STT 약 19:31–20:05): 해면정맥동까지 종양이 들어가 있으면 수술로 들어갈 수 없다. 그래서 cavernous sinus invasion이 있냐 없냐를 반드시 본다.',
  '영상 소견: 덩이가 옆 해면정맥동까지 퍼짐.', E('22','19:31–20:05')),
C('tp-img2-16', '📷 64세 남자가 갑자기 생긴 심한 두통과 시야장애로 왔다. 왼쪽부터 T2(sagittal·coronal), 조영 전 coronal T1, 조영 전 CT다(빨간 화살표). 진단은?',
  ['apo','macro','rcc','hyp','cranio'],
  '뇌하수체졸중(pituitary apoplexy)이다 – 원래 있던 선종 안에 출혈·경색이 생겨 갑작스런 두통·시야장애가 왔다.\n'
  '📷 영상 소견: T2 – sella 덩이가 불균질(heterogeneous). 조영 전 T1 – 덩이 안이 밝음(출혈 의심). 조영 전 CT – 덩이 안이 주변보다 밝음(출혈).\n'
  '강의록 p.23 ★: 64세 남자, 갑자기 발생한 두통, visual field defect(+) · 발생기전: hemorrhage or infarction, within pre-existing adenoma · 증상: 갑작스런 심한 두통, 시야장애, 안구통, 뇌하수체기능저하.\n'
  '교수님(STT 약 20:05–21:01): 선종이 있는 줄 모르다가 갑자기 출혈이나 경색이 생기면 심한 두통·시야 이상이 나타나고, MR에서 출혈이 의심된다.',
  '영상 소견: 갑작스런 증상 + 불균질 덩이 안 출혈(조영 전 T1·CT 고신호).', E('23','20:05–21:01')),
C('tp-img2-17', '📷 우연히 발견된 뇌하수체 병변이다(왼쪽 조영 후 sagittal T1, 오른쪽 위부터 T2·T1·조영증강 – 빨간 화살표는 T2의 낭종 안 저신호 점). 진단은?',
  ['rcc','micro','apo','es','cranio'],
  '라트케 낭종(Rathke\'s cleft cyst)이다 – 전엽·후엽 사이 정중선의 낭종으로 조영되지 않고, T2에서 낭종 안 저신호 결절(intracystic nodule)은 거의 진단적(pathognomonic)이다.\n'
  '📷 영상 소견: 조영 T1 – 둥근 낭종 안은 조영 안 되고 둘레 정상 샘만 조영(빨간 화살표). T2 – 밝은 낭종 안에 작은 어두운 점(intracystic nodule).\n'
  '강의록 p.24: Nonneoplastic cyst · Most are incidental · Midline location(between anterior & posterior lobe) · Intracystic nodule(dot) sign: low SI on T2WI(pathognomonic)(필기 「cyst 안에 nodule이 있으면 99.9% 라트케 낭종」).\n'
  '교수님(STT 약 21:57–23:36): 라트케 낭종은 흔하고 치료가 필요 없다. 낭종 안에 T2 저신호 결절이 있으면 거의 99.9%다.',
  '영상 소견: 정중선 조영 안 되는 낭종 + T2 저신호 낭내 결절.', E('24','21:01–23:36')),
C('tp-img2-18', '📷 다른 환자들의 뇌하수체 낭종 MRI다(왼쪽 T2·T1, 가운데 T1에서 밝은 낭종, 오른쪽 안장 위 낭종 – 빨간 화살표). 조영이 안 되는 이 낭종의 진단으로 가장 알맞은 것은?',
  ['rcc','apo','phys','micro','germ'],
  '라트케 낭종이다 – T1에서 저신호 50%, 고신호 50%이고, 안장 안뿐 아니라 안장 위(suprasellar)에도 생길 수 있다.\n'
  '📷 영상 소견: 왼쪽 – T2에서 밝고 T1에서 어두운 낭종. 가운데 – T1에서 밝은 낭종(T1 hyperintensity). 오른쪽 – 안장 위 stalk 쪽의 낭종.\n'
  '강의록 p.25: T1WI – hypointense(50%), hyperintense(50%) · Suprasellar location(필기 「아래쪽에서 올라와서 sphenoid sinus나 stalk 쪽에도 생성 가능」).\n'
  '교수님(STT 약 24:30): 낭종이라 T2 고신호·T1 저신호·조영 안 됨이 맞지만 절반 정도는 T1에서 밝고, 아래쪽·위쪽 stalk 쪽에도 생긴다.',
  '영상 소견: 조영 안 되는 낭종, T1 저·고신호 반반, 안장 위 가능.\n🆚 거대선종이랑 구별: 왼쪽 위 T2에서 위로 동그랗게 솟아 눈사람처럼 보일 수 있지만, ① T2에서 물처럼 새하얗고 속이 균일 ② 조영이 안 돼(선종은 고형이라 조영됨) ③ 왼쪽 아래 T1에선 까맣고 가운데 T1에선 하얘 = 낭 내용물 차이(T1 저·고신호 반반, p.25) ④ 크기도 1–2 cm로 작아. 거대선종은 1 cm 넘는 고형 덩이가 조영되고 안장을 넓히며 위로 자라 허리가 잘록한 눈사람(p.20)이야. 문제 글의 「조영이 안 되는 낭종」이 결정적 단서.', E('25','24:30')),
C('tp-img2-19', '📷 성장호르몬 결핍으로 MRI를 찍은 4세 남아의 조영 후 sagittal T1이다(빨간 화살표). 가장 알맞은 해석은?',
  ['incid','micro','apo','es','germ'],
  '뇌하수체 우연종(incidentaloma) – 우연히 발견된 작은 낭종이고 성장호르몬 결핍의 원인이 아니다.\n'
  '📷 영상 소견: 조영되는 뇌하수체 아래쪽에 조영 안 되는 작고 어두운 낭종(화살표).\n'
  '강의록 p.26: Pituitary incidentaloma – 15–20% on T1WI C+ scan · Non-enhancing lesion · Benign nonneoplastic cyst(such as Rathke\'s cleft cyst) >> nonfunctioning adenoma · 4/M, growth hormone deficiency.\n'
  '교수님(STT 약 25:26–26:26): 성장호르몬이 적게 분비된다고 찍었는데 gland 안에 조그만 낭종이 있었다. 이 낭종이 원인은 아니고 우연히 발견된 것이다.',
  '영상 소견: 조영 안 되는 작은 낭종 – 증상과 무관한 우연종.', E('26','24:30–26:26')),
C('tp-img2-20', '📷 sagittal 조영 T1이다(흰 화살표 – 뇌하수체 줄기가 덩이처럼 두꺼워짐). 이 소견을 보일 수 있는 질환은?',
  ['lch','rcc','es','apo','micro'],
  '랑게르한스세포 조직구증(LCH)이다 – pituitary stalk을 침범해 덩이처럼 두꺼워지게 하는 질환이다. 다만 stalk 침범 질환들은 영상이 비특이적이라 나이·전신질환·원발암 같은 임상 소견으로 감별한다.\n'
  '📷 영상 소견: 뇌하수체 줄기(stalk)가 정상(아래 2 mm 이하·위 3–4 mm)보다 훨씬 두껍게 덩이처럼 조영됨(화살표).\n'
  '강의록 p.27–28: Pituitary stalk이 두꺼워지거나 종양처럼 보이는 경우 – Germinoma, Langerhans cell histiocytosis, Lymphoma, Leukemia, Metastasis, Sarcoidosis, Tuberculosis, Hypophysitis · 영상 소견은 비특이적 → 임상 소견 중요 · p.28 Langerhans cell histiocytosis.\n'
  '교수님(STT 약 27:25): LCH 환자였는데 stalk의 mass 같이 보인다.',
  '영상 소견: stalk이 덩이처럼 두꺼워짐 = stalk 침범 질환.', E('27–28','26:26–27:25')),
C('tp-img2-21', '📷 coronal 조영 T1이다(흰 화살표 – 안장 위 stalk 자리의 덩이). 이 소견을 보일 수 있는 질환은?',
  ['germ','rcc','es','cdi','micro'],
  '종자세포종(germinoma)이다 – stalk을 침범해 덩이로 보이는 질환이다(영상 비특이적, 임상 소견으로 감별).\n'
  '📷 영상 소견: 뇌하수체 위 stalk 자리에 둥글게 조영되는 덩이(화살표).\n'
  '강의록 p.27–28: stalk 침범 질환 – Germinoma 등 · 영상 소견은 비특이적 → 임상 소견(나이, 전신질환 동반 여부) 중요 · p.28 Germinoma.\n'
  '교수님(STT 약 27:25): 이 환자는 germinoma 환자였는데 stalk의 mass 같은 게 보인다.',
  '영상 소견: stalk 자리 덩이 = stalk 침범 질환.', E('27–28','26:26–27:25')),
C('tp-img2-22', '📷 두 환자의 coronal 조영 T1이다(흰 화살표 – 왼쪽은 stalk이 살짝, 오른쪽은 샘과 stalk이 함께 크게 두꺼워짐). 이 소견을 보일 수 있는 염증 질환은?',
  ['hyp','rcc','es','apo','micro'],
  '뇌하수체염(hypophysitis)이다 – stalk이 살짝~많이 두꺼워지고 샘과 stalk을 함께 침범할 수 있다(영상 비특이적, 임상 소견으로 감별).\n'
  '📷 영상 소견: 왼쪽 – stalk이 정상보다 약간 두꺼움. 오른쪽 – 뇌하수체와 stalk이 함께 크게 부풀어 강하게 조영(샘 + stalk 침범).\n'
  '강의록 p.27–28: stalk 침범 질환 – … Sarcoidosis, Tuberculosis, Hypophysitis(필기 「대부분 tumor, inflammation도 있음」) · p.28 Hypophysitis(Gland + stalk 침범).\n'
  '교수님(STT 약 27:25): 이 환자는 hypophysitis인데 stalk이 살짝 두꺼워져 있고, 이 환자는 되게 많이 두꺼워져 있다.',
  '영상 소견: stalk(±샘) 두꺼워짐 = 염증성 stalk 침범.', E('27–28','26:26–27:25')),
# ══ 갑상선 ══
M('tp-img2-23', '📷 갑상선 transverse 도플러 초음파 두 장이다(위·아래). 아래 사진의 소견과 이런 소견을 보이는 대표 질환은?',
  ['혈류 증가 – 그레이브스병 같은 질환','혈류 증가 – 정상 갑상선','혈류 감소 – 그레이브스병','혈류 정상 – 아급성 갑상선염 확진','혈류 증가 – 부갑상선 선종'],
  '아래 사진은 갑상선 혈류 증가(increased vascularity)다 – 정상(위)은 혈관이 몇 개 보이는 정도이고, 그레이브스병처럼 혈류가 크게 올라가는 질환에서 아래처럼 보인다.\n'
  '📷 영상 소견: 위 – 실질에 빨강·파랑 혈관 신호가 몇 개(normal vascularity). 아래 – 실질 전체에 혈관 신호가 빽빽함(increased vascularity).\n'
  '강의록 p.33: Superior·Inferior thyroidal artery · Normal vascularity · Increased vascularity.\n'
  '교수님(STT 약 30:07–31:09): 정상 도플러는 혈관이 몇 개 보이는 정도이고 개수 기준은 없다. 눈으로 익혀 두면 그레이브스병처럼 혈류가 올라가는 질환에서 아래 사진 같은 현상을 알 수 있다.',
  ['정답 – 영상 소견: 실질 전체 혈관 신호 증가(p.33·48).',
   '✖ 정상은 혈관이 몇 개 정도(위 사진)(STT 30:07).',
   '✖ 그레이브스병은 혈류 증가(p.48).',
   '✖ 갑상선염의 혈류는 다양해 진단 기준이 아님(p.51).',
   '✖ 부갑상선 선종은 갑상선 뒤 결절의 혈류(p.56).'],
  E('33','30:07–31:09')),
M('tp-img2-24', '📷 갑상선 결절 초음파 두 장이다(왼쪽·오른쪽 – 빨간 화살표). 왼쪽 결절의 에코로 옳은 것은?',
  ['저에코 – 주변 실질보다 어두움','등에코 – 주변 실질과 비슷함','고에코 – 주변 실질보다 밝음','무에코 – 순수 낭종','해면 모양 – 작은 낭이 모임'],
  '왼쪽 결절은 저에코(hypoechoic)다 – 결절 에코는 주변 갑상선 실질을 기준으로 정한다. 오른쪽은 실질과 비슷한 등에코(isoechoic)다.\n'
  '📷 영상 소견: 왼쪽 – 화살표 안 결절이 주변 실질보다 확실히 어두움. 오른쪽 – 결절이 주변 실질과 밝기가 비슷해 화살표로만 경계가 보임.\n'
  '강의록 p.35–36: Echogenicity – Hypoechoic / Isoechoic / Hyperechoic · Hypoechoic·Isoechoic 사진.\n'
  '교수님(STT 약 32:00·33:57): 갑상선 실질의 에코를 기준으로 비슷하면 iso, 낮으면 hypo, 높으면 hyper다.',
  ['정답 – 영상 소견: 실질보다 어두움 = hypoechoic(p.36).',
   '✖ 등에코는 오른쪽 결절(p.36).',
   '✖ 실질보다 밝지 않음.',
   '✖ 순수 낭종은 까만 무에코(p.37).',
   '✖ 해면 모양은 작은 낭이 벌집처럼(p.37).'],
  E('35–36','32:00·33:57')),
C('tp-img2-25', '📷 갑상선 결절 초음파다(초록 동그라미 – 강의 자료 표시). 결절 전체가 작은 구멍이 뚫린 것처럼 보인다. 이 결절로 가장 알맞은 것은?',
  ['spong','ptc','tcyst','thy','pta'],
  '해면 모양 결절(spongiform nodule)이다 – 결절 전체가 작은 낭이 모인 구멍 뚫린 모양으로, 악성 확률이 거의 없어 양성(K-TIRADS 2)으로 본다.\n'
  '📷 영상 소견: 경계 좋은 결절 안이 작은 무에코 구멍(미세 낭)들로 벌집·스펀지처럼 채워짐.\n'
  '강의록 p.37: Internal content – Solid / Cyst / Partially cystic / Spongiform · p.43 Isoechoic spongiform → Benign(K-TIRADS 2).\n'
  '교수님(STT 약 33:57): 해면 모양을 따로 구분하는 이유는 해면 모양으로 보이면 거의 양성이라 악성 확률이 거의 없기 때문이다.',
  '영상 소견: 작은 낭이 모인 스펀지 모양 = 거의 양성.', E('37·43','33:57')),
M('tp-img2-26', '📷 갑상선 결절 초음파 두 장이다(빨간 화살표). 두 결절에 공통인 모양(shape) 소견은?',
  ['nonparallel(taller than wide) – 악성 의심','parallel(round or ovoid) – 의심 소견 아님','해면 모양(spongiform) – 양성','불규칙 경계 없이 매끈한 타원형','순수 낭종 – 무에코'],
  '두 결절 모두 위아래로 키가 큰 nonparallel(taller than wide) 모양이다 – 저에코 고형 결절에서 악성 의심 소견(suspicious feature)이다.\n'
  '📷 영상 소견: 결절의 위아래 길이가 좌우 폭보다 길어 피부에 수직으로 선 모양(화살표 사이 폭이 좁음).\n'
  '강의록 p.38: Parallel(round or ovoid) · Nonparallel(taller than wide)(빨간 필기 「기억을 하고 계시면 됩니다」) · p.41 ★ 2. Nonparallel orientation.\n'
  '교수님(STT 약 32:58·34:49): 좌우 방향을 기준으로 평행하면 parallel, 좌우에 수직으로 키가 크면 nonparallel이다 – 「얘는 키가 크다」로 기억한다.',
  ['정답 – 영상 소견: 키가 폭보다 큼(p.38).',
   '✖ parallel은 좌우로 긴 둥근·타원형(p.38 왼쪽).',
   '✖ 해면 모양은 작은 낭이 모인 결절(p.37).',
   '✖ 모양은 키가 큰 쪽(p.38).',
   '✖ 고형 저에코 결절(p.38).'],
  E('38·41','32:58·34:49')),
M('tp-img2-27', '📷 갑상선 결절 초음파 두 장이다. 두 결절의 경계(margin) 소견으로 옳은 것은?',
  ['불규칙(irregular) – 울퉁불퉁·뾰족뾰족','매끈하고 잘 그려짐(well-defined smooth)','경계 일부만 안 보임(ill-defined)','얇은 테두리 석회화(rim calcification)','comet tail artifact'],
  '두 결절 모두 경계가 울퉁불퉁하거나 뾰족뾰족한 불규칙 경계(irregular margin)다 – 저에코 고형 결절에서 악성 의심 소견이다.\n'
  '📷 영상 소견: 저에코 결절의 가장자리가 매끈한 선이 아니라 들쭉날쭉·뾰족하게 주변으로 뻗음.\n'
  '강의록 p.39: Well-defined smooth · Ill-defined · Irregular(필기 「울퉁불퉁」) · p.41 ★ 3. Irregular margin.\n'
  '교수님(STT 약 34:49–35:34): 울퉁불퉁하거나 뾰족뾰족한 것은 다 irregular, 매끈하면 smooth라고 한다.',
  ['정답 – 영상 소견: 들쭉날쭉한 경계(p.39 Irregular).',
   '✖ smooth는 매끈하게 잘 그려진 경계(p.39 왼쪽 위).',
   '✖ ill-defined는 어디는 보이고 어디는 안 보이는 경계(p.39 왼쪽 아래).',
   '✖ 테두리 석회화는 밝은 테(p.40).',
   '✖ comet tail은 하얀 점 뒤 꼬리(양성, p.43).'],
  E('39·41','34:49–35:34')),
M('tp-img2-28', '📷 갑상선 결절 초음파다(초록 동그라미 – 강의 자료 표시). 결절 안의 작은 하얀 점들의 이름은?',
  ['미세석회화(microcalcification, <2 mm)','거대석회화(macrocalcification)','테두리 석회화(rim calcification)','comet tail artifact','해면 모양 미세 낭'],
  '결절 안의 2 mm 미만 작은 하얀 점은 미세석회화(microcalcification)다 – 석회화(미세·거대)는 악성 의심 소견이다. 아주 작으면 그림자가 안 보여 요즘은 echogenic foci라고도 한다.\n'
  '📷 영상 소견: 저에코 결절 안에 작고 밝은 점(echogenic foci)이 여러 개 흩어짐 – 큰 덩어리 석회화나 테두리 모양 아님.\n'
  '강의록 p.40: Microcalcification < 2mm > Macrocalcification · Rim or dense calcification · p.41 ★ 4. Calcification(micro- or macro-).\n'
  '교수님(STT 약 35:34–36:31): 석회화 정의는 뒤에 shadowing이 있어야 하는데 아주 작으면 있는지 몰라 요즘은 echogenic foci라 하고, 석회화가 있으면 일단 악성 쪽으로 본다.',
  ['정답 – 영상 소견: 결절 안 작은 하얀 점들(p.40 왼쪽).',
   '✖ 거대석회화는 2 mm 넘는 큰 석회화 + 뒤 그림자(p.40 오른쪽).',
   '✖ 테두리 석회화는 결절 둘레의 밝은 테(p.40 아래).',
   '✖ comet tail은 낭성 결절 안 하얀 점 뒤에 꼬리가 붙음(양성, p.43).',
   '✖ 해면 모양은 까만 작은 구멍(p.37).'],
  E('40–41','35:34–36:31')),
C('tp-img2-29', '📷 갑상선 결절 초음파 세 장이다. 모두 저에코 고형 결절에 nonparallel·불규칙 경계·석회화 같은 소견을 보인다. 가장 의심되는 진단은?',
  ['ptc','spong','tcyst','sub','pta'],
  '갑상선 유두암(papillary thyroid carcinoma)이다 – 저에코 고형 결절이면서 의심 소견(nonparallel·불규칙 경계·석회화) 중 하나만 있어도 악성도가 확 올라간다(K-TIRADS 5 → 조직검사).\n'
  '📷 영상 소견: 세 결절 모두 주변보다 어두운 고형 결절, 키가 크거나(nonparallel) 경계가 울퉁불퉁하고, 안에 하얀 점(석회화)이 보이기도 함.\n'
  '강의록 p.41 ★: 악성 갑상선 결절의 초음파 특징 – 1. Hypoechoic solid 2. Nonparallel orientation 3. Irregular margin 4. Calcification · Papillary thyroid carcinoma.\n'
  '교수님(STT 약 36:31–37:31): 기본적으로 hypoechoic solid이면서 세 가지 중 한 가지만 동반돼도 악성도가 확 올라간다. 여기 설명하는 것은 거의 유두암 소견이다.',
  '영상 소견: 저에코 고형 + 의심 소견 = 유두암(악성 결절).', E('41','36:31–37:31')),
C('tp-img2-30', '📷 빠르게 커지는 목 덩이로 온 노인 환자의 초음파(왼쪽)와 조영 CT(가운데 axial, 오른쪽 coronal)다. 가장 알맞은 진단은?',
  ['atc','ptc','graves','sub','ptca'],
  '역형성 갑상선암(anaplastic thyroid carcinoma)이다 – 노인에서 생기는 아주 공격적인 암으로 크고 주변을 침윤하며 일찍 전이한다.\n'
  '📷 영상 소견: 초음파 – 경계가 불분명한 크고 불균질한 덩이. CT – 갑상선 한쪽에 큰 저음영 종괴가 기관을 밀고 주변으로 퍼짐, coronal에서 아래 종격동 쪽까지 큼.\n'
  '강의록 p.42: Anaplastic thyroid carcinoma – Old age · More aggressive(invasive) · Early metastasis(LN or distant)(필기 「엄청 공격적인 cancer」).\n'
  '교수님(STT 약 37:31): 갑상선암 중 highly aggressive한 암으로 심하면 진단 후 1년 이내에 돌아가시고 전이도 잘 된다. 영상 특징은 없어 이런 것을 보고 판단한다.',
  '영상 소견: 노인의 크고 침윤성인 갑상선 종괴.', E('42','37:31')),
M('tp-img2-31', '📷 조직검사로 갑상선암을 진단받은 환자의 수술 전 초음파(왼쪽)와 CT(오른쪽)다. 빨간 화살표는 종양 앞쪽 경계, 파란 화살표는 갑상선 밖 경부 구조물을 가리킨다. 파란 화살표의 소견은?',
  ['경부 림프절 전이(LN metastasis)','갑상선 밖 침범(extrathyroidal invasion)','부갑상선 선종','갑상선 낭종','정상 경동맥'],
  '파란 화살표는 경부 림프절 전이(LN metastasis), 빨간 화살표는 갑상선 밖 침범(extrathyroidal invasion)이다 – 수술 전 초음파·CT로 이 둘을 보는 것이 병기 결정(T·N staging)이다.\n'
  '📷 영상 소견: 초음파 아래 – 갑상선 옆 경부에 둥글게 커진 림프절(파란 화살표). CT – 경부 여러 곳에 커진 림프절(파란 화살표), 갑상선 종양이 피막 밖으로 나감(빨간 화살표).\n'
  '강의록 p.46: Cancer staging → US & CT(T & N staging) – extrathyroidal invasion(빨간 화살표) & LN metastasis(파란 화살표) 유무 확인.\n'
  '교수님(STT 약 45:04–46:01): 갑상선 밖으로 나갔냐 안 나갔냐를 보는 것이 첫 번째(T2·T3의 차이), 림프절이 두 번째다.',
  ['정답 – 영상 소견: 갑상선 밖 경부 림프절이 커짐(p.46 파란 화살표).',
   '✖ 갑상선 밖 침범은 빨간 화살표(p.46).',
   '✖ 부갑상선 선종은 갑상선 바로 뒤 결절 + 고칼슘혈증(p.57).',
   '✖ 낭종은 무에코(p.37).',
   '✖ 화살표는 커진 림프절(p.46).'],
  E('46','45:04–46:01')),
C('tp-img2-32', '📷 40세 여자의 갑상선 영상이다(위 작은 사진·오른쪽 아래 작은 CT = 비교용 정상 갑상선). 가운데 초음파·도플러, 오른쪽 조영 CT·갑상선 스캔이다. 진단은?',
  ['graves','thy','sub','atc','ptc'],
  '그레이브스병 – 미만성 갑상선종(diffuse goiter)이다. 에코는 정상과 비슷하고 크기만 커지며(협부 두꺼움), 도플러에서 혈류가 많이 증가한다.\n'
  '📷 영상 소견: 초음파 – 정상(위 작은 사진)과 에코는 비슷한데 갑상선이 훨씬 크고 협부가 두꺼움. 도플러 – 실질 전체에 혈관 신호 증가. CT – 양쪽 엽이 크게 커짐(정상 크기 CT와 비교). 스캔 – 양쪽 엽 전체가 고르게 진함.\n'
  '강의록 p.48 ★: Diffuse goiter – Grave\'s disease, 40세 여자 · 정상 갑상선 에코 & 크기 · 정상 갑상선 크기(필기 「혈관 많이 증가되어 있음」).\n'
  '교수님(STT 약 46:01–47:19): 에코는 비슷하면서 크기만 커지고, CT에서도 협부가 많이 두꺼워져 있다. 도플러를 해 보면 혈류가 많이 늘어 있다.',
  '영상 소견: 에코 정상·크기 증가·혈류 증가 = 미만성 갑상선종.', E('48','46:01–47:19')),
C('tp-img2-33', '📷 갑상선 transverse 초음파 두 장이다(왼쪽 – 미만성으로 거칠고 어두운 에코, 오른쪽 – 불균질하고 결절처럼 지저분한 에코). 공통 진단으로 가장 알맞은 것은?',
  ['thy','graves','ptc','spong','pta'],
  '갑상선염(thyroiditis)이다 – 실질 에코가 거칠거나(coarse) 불균질(heterogeneous)하다. 정상 갑상선 초음파를 머릿속에 넣고 비교해야 한다. 갑상선염의 종류는 초음파로 구별할 수 없다.\n'
  '📷 영상 소견: 왼쪽 – 실질 전체가 정상보다 어둡고 거칢(diffuse, coarse, hypoechoic). 오른쪽 – 실질이 얼룩덜룩 지저분하고 안에 결절 같은 부분(diffuse, heterogeneous, nodular).\n'
  '강의록 p.49: Thyroiditis – Coarse or heterogeneous echogenicity · Diffuse, coarse, hypoechoic · Diffuse, heterogeneous, nodular(빨간 필기 「정상사진을 머리속에 넣고 계셔야 합니다」).\n'
  '교수님(STT 약 47:19–48:20): 갑상선염 진단은 에코 텍스처만 본다 – coarse하거나 heterogeneous한 것이다. 정상 사진과 비교하면 에코가 떨어지고 지저분한 것을 알 수 있다.',
  '영상 소견: 미만성으로 거칠고 불균질한 실질 에코 = 갑상선염.', E('49','47:19–48:20')),
C('tp-img2-34', '📷 갑상선 초음파 두 장이다(왼쪽 longitudinal – 여러 군데 경계 불분명한 저에코, 오른쪽 transverse – 양쪽 엽에 작은 낭 같은 저에코가 흩어짐, 초록 동그라미는 강의 자료 표시). 진단으로 가장 알맞은 것은?',
  ['thy','graves','atc','spong','pta'],
  '갑상선염(thyroiditis)이다 – 다초점의 경계 불분명한 저에코 결절 모양(multifocal, poorly defined, hypoechoic, nodular)이나 스위스 치즈 모양(small scattered cystic like)으로도 보인다.\n'
  '📷 영상 소견: 왼쪽 – 정상 에코 사이에 크기·모양이 다양한 어두운 부분이 여러 군데. 오른쪽 – 양쪽 엽에 작은 낭처럼 어두운 점들이 흩어진 스위스 치즈 모양.\n'
  '강의록 p.50: Thyroiditis – Multifocal, poorly defined, hypoechoic, nodular · Swiss-cheese appearance(small scattered cystic like).\n'
  '교수님(STT 약 48:20–49:13): 간혹 다발성으로 여러 크기·모양의 저에코가 있기도 하고, 아주 작은 낭종 같은 부위가 흩어진 스위스 치즈 모양으로도 보인다.',
  '영상 소견: 다초점 저에코·스위스 치즈 = 갑상선염.', E('50','48:20–49:13')),
M('tp-img2-35', '📷 두 갑상선염 환자의 도플러 초음파다(왼쪽 혈류 정상, 오른쪽 혈류 증가). 갑상선염의 혈류에 대한 해석으로 옳은 것은?',
  ['다양하다 – 혈류 아닌 실질 에코로 평가','항상 증가 – 혈류로 진단','항상 감소 – 혈류로 진단','오른쪽만 갑상선염, 왼쪽은 정상','오른쪽은 반드시 그레이브스병'],
  '갑상선염의 크기와 혈류는 다양하다 – 만성 하시모토는 정상이거나 떨어져 있고 급성기에는 올라갈 수 있다. 그래서 혈류가 아니라 실질 에코로 평가한다.\n'
  '📷 영상 소견: 왼쪽 – 거친 실질에 혈관 신호가 몇 개(normal vascularity). 오른쪽 – 실질 전체에 혈관 신호가 빽빽함(hypervascularity).\n'
  '강의록 p.51: Thyroiditis – Size & Vascularity → variable · Normal vascularity · Hypervascularity(필기 「뭐만 보고 평가하시면 됩니다, 다양할 수가 있어서」).\n'
  '교수님(STT 약 49:13–50:07): 만성 하시모토 같은 경우는 정상이거나 떨어져 있고, 급성기에는 올라가 있다. 혈류를 보고 평가하는 게 아니고 실질 에코만 보고 평가한다.',
  ['정답 – 영상 소견: 같은 갑상선염인데 혈류가 정상·증가로 다름(p.51).',
   '✖ 다양(p.51).',
   '✖ 다양(p.51).',
   '✖ 두 사진 모두 갑상선염(p.51).',
   '✖ 혈류 증가만으로 그레이브스병이라 하지 않음 – 에코로 평가(STT 50:07).'],
  E('51','49:13–50:07')),
C('tp-img2-36', '📷 상기도 감염 뒤 목 앞이 아프고 ESR이 오른 환자의 갑상선 초음파다(왼쪽 transverse, 오른쪽 longitudinal – 초록 선은 강의 자료 표시). 한쪽 엽에 경계가 불분명한 저에코가 보인다. 진단은?',
  ['sub','graves','ptc','atc','tcyst'],
  '아급성 갑상선염(subacute thyroiditis)이다 – 상기도 감염 뒤 압통·ESR 증가라는 임상 배경에, 초음파에서 한쪽 또는 양쪽 엽의 경계 불분명한 지도 모양 저에코가 보인다.\n'
  '📷 영상 소견: 한쪽 엽에 경계가 흐릿한 넓은 저에코 부위(국소적 지도 모양) – 둥근 결절처럼 경계가 뚜렷하지 않음.\n'
  '강의록 p.52: Subacute thyroiditis – 주로 상기도 감염 후, 압통, ESR 증가(「압통」 분홍 동그라미) · 한쪽 또는 양엽에 경계가 불분명한 저에코 음영, 국소적 지도모양 병변(필기 「이런 임상적 배경이 중요함」).\n'
  '교수님(STT 약 50:07–51:07): 아급성 갑상선염은 상기도 감염 후 생기고 압통이 생기는 특징이 있어 이런 임상 배경과 맞추어 진단한다. 에코가 떨어진 부분을 결절로 오해할 수도 있다.',
  '영상 소견: 압통·ESR↑ + 경계 불분명한 지도 모양 저에코.', E('52','50:07–51:07')),
# ══ 부갑상선 ══
C('tp-img2-37', '📷 갑상선 유두암 수술 전 혈액검사에서 칼슘 13.1 mg/dl(↑)·인 2.1 mg/dl(↓)·PTH 170.6 pg/ml(↑)인 76세 여자의 영상이다(왼쪽 초음파·도플러, 가운데 99mTc MIBI 스캔, 오른쪽 위 SPECT/CT, 오른쪽 아래 조영 CT – 노란 화살표). 노란 화살표 병변의 진단은?',
  ['pta','ptca','ptcy','lnm','spong'],
  '부갑상선 선종(parathyroid adenoma)이다 – 일차성 부갑상선기능항진증(칼슘↑·인↓·PTH↑)에서 갑상선 뒤 덩이가 보이면 선종으로 본다. MIBI 스캔에서 섭취가 남아 특이도가 높다.\n'
  '📷 영상 소견: 초음파 – 왼쪽 갑상선 뒤쪽에 저에코 타원형의 경계 좋은 고형 결절, 도플러 혈류 있음. MIBI 스캔·SPECT/CT – 같은 자리에 섭취(진한 점). CT – 갑상선 뒤 결절(오른쪽 갑상선에는 석회화된 유두암이 따로 보임).\n'
  '강의록 p.57 ★: Parathyroid adenoma – 76세 여자, PTC 진단 후 수술 위해 시행한 혈액검사 Total calcium 13.1, Phosphorous 2.1 → PTH 170.6 · 초음파 · Parathyroid SPECT/CT(99mTc+MIBI) · 조영증강 CT(필기 「초음파나 CT로는 뭘 알 수가 없음, 그래서 특이성이 떨어짐, 반면 scan은 특이성이 높음」) · p.56 Hypoechoic, oval or round, well-circumscribed solid lesion, hypervascular.\n'
  '교수님(STT 약 54:00–55:52): 칼슘이 올라가고 인이 떨어져 PTH를 검사했더니 올라가 있었다. 초음파에서 왼쪽 갑상선 뒤에 덩이가 보였고 CT·MIBI에서도 보였다. 임상 소견상 선종 가능성이 높아 선종이라 진단하는 것이고, 초음파·CT만으로는 특이도가 떨어지고 MIBI는 특이도가 높다.',
  '영상 소견: 일차성 HPT + 갑상선 뒤 저에코 결절 + MIBI 섭취.', E('56–57','54:00–55:52')),
M('tp-img2-38', '📷 피로감이 심하고 골다공증을 진단받은 37세 여자(칼슘 13.3 mg/dl·인 2.3 mg/dl·PTH 378.1 pg/ml)의 초음파·도플러(왼쪽)와 MIBI SPECT/CT·스캔(오른쪽)이다. 수술 후 병리 진단은 부갑상선 암이었다. 이 증례에 대한 설명으로 옳은 것은?',
  ['영상은 선종과 구별 안 됨 – 암은 매우 드묾','초음파에 암 특유의 소견이 있어 수술 전 확진','MIBI 스캔에 섭취가 없어 암으로 진단','부갑상선 암이 기능항진증의 가장 흔한 원인','혈청 칼슘이 정상이라 암을 의심'],
  '부갑상선 암은 매우 드물고, 초음파(큰 저에코 덩이, 혈류)와 MIBI(섭취) 모두 선종처럼 보여 영상으로는 알 수 없었다 – 수술 후에야 암으로 나온 증례다. 이런 영상이면 보통 선종이나 증식으로 본다.\n'
  '📷 영상 소견: 초음파 – 갑상선 뒤쪽에 크고 긴 저에코 덩이(초록 표시), 도플러 혈류. SPECT/CT·스캔 – 덩이에 강한 섭취. 선종 증례(p.57)와 같은 양상.\n'
  '강의록 p.58: Parathyroid carcinoma – 37세 여자, 평소 피로감, 골다공증, Total calcium 13.3, PTH 378.1(빨간 필기 「영상으로 모르고 수술했는데 carcinoma가 나온 거임, 중요한 건 very rare → 이런 경우에 adenoma or hyperplasia라고」) · p.56 Similar findings to parathyroid adenoma, very rare, large, ill-defined, metastasis.\n'
  '교수님(STT 약 55:52–56:52): 굉장히 드물지만 가져와 봤다. 초음파·MIBI 모두 똑같이 보였고 수술했더니 암이었다 – 영상에서는 알 수가 없다. 중요한 건 very rare라는 것이다.',
  ['정답 – 영상 소견: 선종과 같은 양상, 수술 후 암(p.58).',
   '✖ 영상으로 알 수 없음(STT 56:52).',
   '✖ 이 증례는 MIBI 섭취가 있음(p.58).',
   '✖ 가장 흔한 원인은 선종(p.56).',
   '✖ 칼슘 13.3으로 상승(p.58).'],
  E('56·58','55:52–56:52')),
C('tp-img2-39', '📷 갑상선 아래쪽에 낭종이 발견된 환자의 초음파(위 두 장)와 coronal CT(아래)다. 혈청 칼슘·PTH는 정상이었고, 초음파 유도 흡인액의 PTH가 높았다. 진단은?',
  ['ptcy','tcyst','pta','ptca','spong'],
  '부갑상선 낭종(parathyroid cyst)이다 – 대부분 비기능성이라 혈청 칼슘·PTH가 정상이고 아래쪽 극에 잘 생기며, 흡인액 PTH 상승으로 부갑상선 기원을 확인한다.\n'
  '📷 영상 소견: 초음파 – 갑상선 아래쪽에 벽이 얇고 속이 완전히 까만(무에코) 단순 낭종, 속에 회색 고형 부분이 없어. 🆚 선종이면 「저에코 타원형 경계 좋은 고형 결절」(회색 알갱이가 차 있음) + 도플러 혈류 많음(polar vessel)이야(강의록 p.56). 단 선종도 가끔 낭성 변화가 있어(p.56) – 그래서 결정타는 흡인액 PTH↑ + 혈청 Ca·PTH 정상(비기능성 낭종). CT – 목 아래쪽(갑상선 아래)에 경계 좋은 저음영 낭종.\n'
  '강의록 p.59: Parathyroid cyst – Non-functioning cyst >> functioning cyst · Normal serum calcium & PTH level · Inferior pole is commonly involved · DDx with other cervical cyst(thyroid cyst, thymic cyst, branchial cleft cyst) · US guided FNA → elevated PTH in the aspirated fluid · p.60 Elevated PTH = specific for parathyroid tissue.\n'
  '교수님(STT 약 56:52–57:45): 낭종이 보이면 갑상선에 생긴 건지 부갑상선에 생긴 건지 알기 어렵다. 꼭 확인해야 하면 흡인해서 그 안의 PTH를 본다.',
  '영상 소견: 아래쪽 단순 낭종 + 흡인액 PTH↑(혈청 Ca·PTH 정상).', E('59–60','56:52–57:45')),
]}
