# 야마(기출) – 구역 img2(12/28 1교시 황승배 · 내분비질환의 영상소견). 2차 시험 범위 – 아직 수업 자료(강의록·STT) 없음 → 학습지 기출만.
# 학습지 「2026 내분비대사학 학습지_최종」 「내분비 영상의학」 654–689쪽 전부(텍스트 끝까지 + 쪽 이미지 655–687 확인). 원문·정답 그대로.
# 이미 1차 빌드에 들어간 문항은 다시 넣지 않음(키 충돌) – 목록은 audit/img2_map.md:
#   tnod-usimg·tnod-usben·tnod-usmal(y_tnod) · thy-eyeimg(y_thy) · hpth-img·hpth-bone·hpth-men(y_hpth) · hpf-empty 2011 객44(y_hpf).
# 묶음은 같은 문제(같은 야마)끼리만 묶어 RG 없이 묶음 전체로 킹야를 셈. 그림은 yimg_img2.py, 선지별 해설 yx_img2.py.
S='img2'
HS='황승배'; JK='정경호'; CH='최하영'
Y=[
# ── 뇌하수체졸중(pituitary apoplexy) ──
(S,'img2-apo',2025,'객17','64세 남자 환자가 갑자기 발생한 두통을 주소로 내원하였으며, 시야 검사상 visual field defect가 동반되어 있었다. 다음은 T2 강조영상과 조영 증강 전 T1 강조영상이다(그림). 가장 가능성이 높은 진단은?',
 ['뇌수막종 (Meningioma)',"라트케씨 낭종 (Rathke's cleft cyst)",'뇌하수체 선종 (Pituitary adenoma)','뇌하수체졸중 (Pituitary apoplexy)','뇌하수체염 (Hypophysitis)'],
 [4],'정답 ④ – 갑자기 생긴 두통 + 시야 결손 + MRI에서 sella 부위가 하얗고 불균질(heterogeneous) → 뇌하수체졸중. T2에서 하얗게 보이는 부분은 메트헤모글로빈(출혈)이라고 수업에서 언급. 급성 뇌하수체 출혈·괴사로 생기는 내분비 응급 – 의심되면 대용량 스테로이드부터 주고 영상으로 원인 감별(학습지, 강의록 p.23).',['그림 문항'],HS),  # 학습지 655쪽
(S,'img2-apopick',2019,'객37','다음 그림에서 pituitary apoplexy에 해당되는 영상은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [3],'정답 ③ – ① craniopharyngioma, ② macroadenoma, ③ pituitary apoplexy, ④ macroadenoma, ⑤ macroadenoma. 기존 야마에서 보기 순서만 바뀐 문제(학습지).',['그림 문항','같은 사진 세트가 2018 객26·2011 객26에 순서만 바꿔 나옴'],JK),  # 학습지 666–667쪽
(S,'img2-apopick',2018,'객26','그림에서 보이는 증례중 Pituitary apoplexy에 해당되는 영상은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [1],'정답 ① – ① pituitary apoplexy, ② macroadenoma, ③ craniopharyngioma, ④ aneurysm, ⑤ macroadenoma. Apoplexy = pituitary gland infarction·hemorrhage로 macroadenoma가 갑자기 커지며 headache·vomiting·blindness·cranial nerve palsy(학습지).',['그림 문항'],JK),  # 학습지 671–672쪽
(S,'img2-apopick',2011,'객26','Pituitary gland에 hemorrhage를 일으켜 Pituitary apoplexy를 일으킨 영상은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [3],'정답 ③ – ① craniopharyngioma, ② macroadenoma, ③ pituitary apoplexy, ④ macroadenoma, ⑤ macroadenoma(옛 강의록 PPT 24–25p)(학습지).',['그림 문항'],JK),  # 학습지 686쪽
# ── 낭종·우연종 → 추적 관찰 ──
(S,'img2-rcc',2025,'객18','35세 여자 환자가 두통을 주소로 내원하였으며 뇌자기공명영상에서 뇌하수체가 커져 보인다고 하여 Sellar MRI를 촬영한 사진이다. 다음은 조영증강 후 T1 강조영상과 T2 강조영상이다(그림). 옳은 설명은?',
 ['뇌하수체 선종이다.','내시경을 이용한 경접형동 접근법으로 수술한다.','Cabergoline을 투여한다.','방사선 치료를 한다.','추적 관찰한다.'],
 [5],"정답 ⑤ – 사진은 뇌하수체 낭종(Rathke's cleft cyst): T1·T2 모두 조영증강되지 않는 낭종. 낭종의 기본 접근은 추적 관찰 – 교수님이 공개한 정답 ⑤(별표 슬라이드는 아니었음, 강의록 p.26)(학습지).",['그림 문항','복원자 메모: 증상 없을 때 추적 관찰로 배웠는데 이 환자는 두통이 있는데도 공개 정답은 추적 관찰'],HS),  # 학습지 655쪽
(S,'img2-incid',2023,'객19','8세 여자 아이가 3개월 전부터 가슴에 몽우리가 만져진다고 하여 성조숙증 의심하에 시행한 뇌자기공명영상 사진이다(그림). 가장 적절한 치료는?',
 ['경과 관찰 (observation)','도파민작용제 (dopamine agonist) 약물 투여','스테로이드 (steroid) 약물 투여','접형골경유수술 (transsphenoidal surgery)','개두술 (Craniotomy)'],
 [1],"정답 ① – 뇌하수체에 조영증강되지 않는 낭종 = pituitary incidentaloma(우연히 발견된 증상 없는 양성 낭종) → 처치 없이 경과 관찰. 사춘기 전 소아에선 선종이 거의 없고 조영이 덜 된 부분도 없어 선종 배제. 성조숙증·성장호르몬 저하 감별로 찍은 MRI에서 낭종이 흔히 발견된다고 수업에서 지나듯 말씀(학습지, 문제·답 공개).",['그림 문항'],HS),  # 학습지 657–658쪽
# ── 뇌하수체 선종 MRI 진단 ──
(S,'img2-pa',2023,'객17','70세 여자 환자가 자궁내막암 수술을 위해 입원하여 시행한 검사실 소견은 다음과 같다. 과거력상 Hashimoto\'s thyriditis 진단받았다. 촬영한 뇌자기공명영상 사진이다(그림). 진단명은?\nProlactin = 300ng/ml (N = 2.7~19.7), T3 = 1.77 ng/ml (N = 8~2.2), freeT4 = 9.4pmol/L (N = 11~24), TSH = 7.62mIU/L (N = 0.17~4.05), Anti-Thyroglobulin = 3.51U/mL (N = 0~0.3), ACTH = 36.81pg/mL (N = 10~90)',
 ['뇌수막종(Meningioma)',"라트케씨 낭종(Rathke's cleft cyst)",'뇌하수체선종(pituitary adenoma)','뇌하수체졸중(pituitary apoplexy)','뇌하수체염(Hypophysitis)'],
 [3],"정답 ③ – Prolactin 200 이상이면 prolactinoma를 강하게 의심(단 stalk phenomenon으로도 오를 수 있음), MRI는 diaphragm에 눌려 잘록한 눈사람(snowman) 모양 = pituitary macroadenoma. 라트케 낭종은 낭종이라 low signal, 졸중은 출혈로 불균질(학습지, 황승배 강의록 18–24쪽).",['그림 문항','T3 참고치 「8~2.2」는 학습지 그대로(0.8~2.2의 오타로 보임)'],HS),  # 학습지 656–657쪽
(S,'img2-micro',2022,'객36','35세 여자가 2년 전부터 유즙 분비 과다 소견과 무월경 소견을 보였다. prolactin level = 76.5ng/ml (N=2.7~19.7). 환자의 MRI가 다음과 같은 때(그림), 진단은?',
 ['pituitary apoplexy','pituitary microadenoma','pituitary macroadenoma',"Rathke's cleft cyst",'Hypophysitis'],
 [2],"정답 ② – 유즙분비·무월경·PRL 상승 + MRI의 작은 병변 = pituitary microadenoma. ① apoplexy는 갑작스런 두통·괴사·시야 이상·뇌하수체 기능저하, ③ macroadenoma는 커질 때까지 모르는 비기능성이 많고 시신경 교차 압박·눈사람 모양, ④ 라트케 낭종은 대개 증상 없이 우연히 발견, ⑤ hypophysitis는 stalk가 두꺼워짐(학습지, 강의록 p.16 별표).",['그림 문항'],HS),  # 학습지 659–660쪽
(S,'img2-pamass',2021,'객50','50세 남자가 두통 및 시력저하를 주소로 내원하였다. 두통은 7개월 전부터 발생하였고 2개월 전부터 시력 및 시야 장애가 발생하였고 점진적으로 악화되는 양상이라 하였다. 대광반사 및 안구운동은 정상이었다. 시야 검사에서 bitemporal hemianopsia가 있었다. Brain MRI 소견은 다음과 같다(그림). 진단은?',
 ['Meningioma','Pituitary adenoma','A-COM Aneurysm','Metastatic brain tumor','Hydrocephalus'],
 [2],'정답 ② – 눈사람 모양의 불균질한 macro pituitary adenoma. 종괴 효과로 두통·시력저하, bitemporal hemianopsia가 있지만 대광반사·안구운동이 정상 → 옆의 cavernous sinus가 아니라 위쪽 optic chiasm을 누름. 매년 나오는 형식(학습지).',['그림 문항'],JK),  # 학습지 662쪽
(S,'img2-pamass',2019,'객44','27세 여자가 10년전부터 발생한 말단비대 소견을 주소로 왔다. 이학적 검사 및 신경학적 검사 상 말단 비대 소견 및 양측 측두부 시야 결손 외 특이 소견은 없었다. 호르몬 검사 상 성장 호르몬이 51.0 ng/ml, 프로락틴 호르몬은 26.9ng/ml로 약간 증가된 소견을 보였고, 그외 다른 호르몬은 정상이었다. 시행한 Brain MRI 소견은 다음과 같다(그림). 가장 의심되는 질환은?',
 ['meningioma','pituitary adenoma','A-COM aneurysm','Metastatic brain tumors','hydrocephalus'],
 [2],'정답 ② – 10년 된 말단비대(GH 51) + 양측 측두부 시야 결손(종괴 효과) + 프로락틴 약간 상승 → pituitary adenoma. 사진이 정경호 교수님 강의록의 aneurysm 사진과 비슷해 ③을 고른 동기도 많았음 – 병력과 mass effect 증상부터 보고 고를 것(학습지).',['그림 문항','2019 객43·44는 학습지상 최하영 교수님 출제로 추정'],CH),  # 학습지 670쪽
(S,'img2-pacor',2021,'객53','아래의 영상에 해당되는 가장 가능성이 있는 질환명은?(그림)',
 ['meningioma','pituitary adenoma','craniopharyngioma','aneurysm',"rathke's cleft cyst"],
 [2],'정답 ② – 강의록의 pituitary adenoma 사진: 조영 후 T1에서 조영증강되는 정상 뇌하수체보다 조영이 낮고, 가운데 있어야 할 pituitary stalk이 종양에 밀려 반대쪽으로 기울어짐. 자주 나오니 꼭 알아둘 것(학습지).',['그림 문항'],JK),  # 학습지 663쪽
(S,'img2-pacor',2016,'객12',None,None,None,'',['2016 객12는 2021 객53과 같은 문제(같은 사진, 선지 대소문자만 다름). 학습지 2016 해설: 뇌하수체 윗변이 볼록 → microadenoma'],JK),  # 학습지 676쪽
(S,'img2-loc',2019,'객43','50세 여자가 두통 및 시력저하를 주소로 내원하였다. 두통은 7개월 전부터 발생하였고 2개월 전부터 시력 및 시야 장애가 발생하였고 점진적으로 악화되는 양상이라고 하였다. 대광반사 및 안구운동은 정상이었다. 시행한 시야 검사상 bitemporal hemianopsia가 있었다. 가장 가능성 높은 병변의 위치는?',
 ['pons','frontal lobe','thalamus','pituitary gland','pineal gland'],
 [4],'정답 ④ – pituitary gland의 병변(macroadenoma: 1 cm 이상, 호르몬 활성 적음)이 optic chiasm을 눌러 bitemporal hemianopsia. 대광반사·안구운동 정상 = cavernous sinus 침범 없음(학습지 – 정경호 강의록·박지현 「뇌하수체 전엽 질환」 해리슨 표 참고).',['2019 객43·44는 학습지상 최하영 교수님 출제로 추정'],CH),  # 학습지 669–670쪽
(S,'img2-vf',2013,'객13','다음 영상소견에 의해 나타나는 질환명은?',[],[],
 '주관식으로 둠 – 학습지 정답 ① Bitemporal hemianopsia. 영상은 optic chiasm 부위의 mass로 보이는 MR(학습지).',['학습지에 시험 사진이 복원되어 있지 않고 선지도 ① Bitemporal hemianopsia만 남아 있어(②–⑤ 빈칸) 주관식으로 둠 – 답: Bitemporal hemianopsia'],JK),  # 학습지 680쪽
# ── 감별(진단명이 다른 영상·고르기) ──
(S,'img2-diffpick',2020,'객46','그림에서 보이는 질환 중 진단명이 다른 영상은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [1],'정답 ① – ① craniopharyngioma, ②–⑤ macroadenoma. 교수님이 작년 기출(2019 객37)을 참고하라고 했는데 살짝 바뀌어 나옴(학습지).',['그림 문항'],JK),  # 학습지 664–665쪽
(S,'img2-diffpick',2014,'객31','다음 사진 중 다른 진단명을 갖는 사진을 고르시오.(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [1],'정답 ① craniopharyngioma – 나머지는 모두 pituitary adenoma(② adenoma: hemorrhage, ③ macroadenoma, ④ macroadenoma CT, ⑤ macroadenoma)(학습지).',['그림 문항'],JK),  # 학습지 680쪽
(S,'img2-cranio',2012,'객37','Craniopharyngioma를 나타내는 영상사진은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [1],'정답 ① – ① Craniopharyngioma, ② Macroadenoma, ③ Pituitary apoplexy, ④·⑤ ②와 같은 macroadenoma(학습지 – 11년도 야마 풀이를 옮김).',['그림 문항'],JK),  # 학습지 683쪽
(S,'img2-papick',2013,'객14','Pituitary adenoma?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [3],'정답 ③ – 학습지 해설: ① meningioma, ② craniopharyngioma, ③ pituitary adenoma(macroadenoma), ④ aneurysm, ⑤ pituitary apoplexy.',['그림 문항','학습지 문제 칸엔 ①·② 사진만 있고 ③–⑤ 사진은 해설 글과 겹쳐 실려 있어(답이 보임) ①·②만 실음'],JK),  # 학습지 680–681쪽
# ── 요붕증 MRI(posterior bright spot) ──
(S,'img2-cdi',2023,'객18','25세 여자 환자가 6개월 전부터 발생한 다음(polydipsia)과 다뇨 (polyuria)를 주소로 내원하였다. 혈액 검사 상 ADH (antidiuretic hormone)는 1.9mg/dl(N:8~20)였다. 다음은 조영증강 전 뇌자기공명영상 사진이다(그림). 가장 가능성이 높은 진단은?',
 ['공터키안증후군(Empty sella syndrome)','뇌하수체 선종(Pituitary adenoma)','원발성다음증(Primary polydypsia)','중추성요붕증(Central diabetes insipidus)','신성요붕증(Nephrogenic diabetes insipidus)'],
 [4],'정답 ④ – 강의록 case 그대로: MRI에서 정상 뇌하수체 후엽의 bright spot이 안 보임 → 대부분 central DI. 감별할 nephrogenic DI·primary polydipsia는 뇌하수체 기능이 정상이라 bright spot이 잘 보임. 소변이 많은데 ADH가 낮다 = 뇌하수체 기능 저하(학습지).',['그림 문항','ADH 단위 「mg/dl」·참고치는 학습지 그대로(시험지 복원). 2022 객37은 같은 ADH 1.9 pg/ml를 신성 요붕증으로 풀었음 – 이 문제는 참고치(8–20)보다 낮다는 뜻'],HS),  # 학습지 657쪽
(S,'img2-ndi',2022,'객37','25세 여성이 다음, 다뇨 증상의 보여 내원하였다. 혈중 ADH수치가 1.9pg/ml이었다. 이 환자의 MRI소견으로 적절한 것은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [2],"정답 ② – 혈중 ADH 1.9 pg/ml(1 초과)라 신성 요붕증(중추성은 1 이하) → 후엽 bright spot이 뚜렷한 ② (뇌하수체는 정상). ① 후엽 bright spot 소실 = 중추성 요붕증, ③ 공터키안 증후군, ④ 복원자도 모름, ⑤ Rathke's cyst(학습지).",['그림 문항'],HS),  # 학습지 660–661쪽
# ── Dynamic contrast enhancement(microadenoma) ──
(S,'img2-dyn',2020,'객47','Pituitary gland에 그림과 같은 질환이 있을 때 진단에 가장 효과적인 방법은?(그림)',
 ['perfusion weighted image','diffusion weighted image','FLAIR','T2 weighted image','dynamic contrast enhancement'],
 [5],'정답 ⑤ – 정상 뇌하수체는 조영 후 전체가 균일하게 enhancement, microadenoma는 일부가 덜 되거나 안 됨 → 사진은 microadenoma. 강의록에 같은 사진: 30초 간격으로 조영제 주입 후 연속 촬영하는 dynamic study로 진단(학습지).',['그림 문항'],JK),  # 학습지 665쪽
(S,'img2-dyn',2017,'객16','Pituitary gland에 microadenoma가 의심될 때 다음 사진과 같은 검사를 하였다(그림). 검사명은?',
 ['Perfusion weighted image','Diffusion weighted image','Dynamic contrast enhancement','T2 weighted image','FLAIR'],
 [3],'정답 ③ Dynamic contrast enhancement – 강의록 사진 그대로. 조영된 정도를 그래프로 보면 microadenoma가 정상 조직과 조영 안 되는 cyst의 중간(학습지).',['그림 문항'],JK),  # 학습지 673–674쪽
(S,'img2-dyn',2015,'객5','Pituitary gland에 microadenoma가 의심될 때 가장 효과적 진단법은?',
 ['Perfusion weighted image','Diffusion weighted image','FLAIR','T2 weighted image','Dynamic contrast enhancement'],
 [5],'정답 ⑤ – 같은 부분을 30초 간격으로 찍는 dynamic enhancement가 microadenoma 진단에 가장 좋은 tool(학습지).',[],JK),  # 학습지 677쪽
# ── 화살표 구조물 이름(sagittal MRI) ──
(S,'img2-arrow',2019,'객38','다음 영상에서 화살표의 이름은?(그림)',
 ['optic chiasm','mammillary body','adenohypophysis','tuber cinereum','pituitary stalk'],
 [1],'정답 ① optic chiasm – 강의록 그림: anterior pit gl(a), posterior pit gl(b), pituitary stalk(c), tuber cinereum(d), mammillary body(e), optic chiasm(f). 지금까지는 stalk·adenohypophysis·neurohypophysis가 나왔고 이번엔 optic chiasm. 출제된 사진을 잘 기억할 것(학습지).',['그림 문항'],JK),  # 학습지 667쪽
(S,'img2-arrow',2018,'객28','다음 영상에서 화살표의 이름은?(그림)',
 ['neurohypophysis','mammillary body','adenohypophysis','tuber cinereum','pituitary stalk'],
 [1],'정답 ① – sagittal 영상에서 화살표가 뒤쪽(후엽)을 가리킴 → neurohypophysis(= posterior pituitary). adenohypophysis = anterior pituitary. 2017년도와 같은 문제(학습지).',['그림 문항'],JK),  # 학습지 672–673쪽
(S,'img2-arrow',2017,'객15',None,None,None,'',['2017 객15는 2018 객28과 같은 문제(같은 사진·같은 정답 ① Neurohypophysis, 선지 ③ 철자 「Sdenohypophysis」만 다름)'],JK),  # 학습지 673쪽
(S,'img2-arrow',2016,'객13','다음 영상에서의 화살표 (C)의 이름은?(그림)',
 ['Neurohypophysis','Mammillary body','Adenohypophysis','Tuber cinereum','Pituitary stalk'],
 [5],'정답 ⑤ – 강의록 그림: (a) anterior pit gl, (b) posterior pit gl, (c) pituitary stalk, (d) tuber cinereum, (e) mammillary body, (f) optic chiasm(학습지).',['그림 문항'],JK),  # 학습지 676–677쪽
(S,'img2-arrow',2015,'객6','다음 화살표 구조물의 이름은?(그림)',
 ['Mammillary body','Pituitary stalk','Adenohypophysis','Tuber cinereum','Neurohypophysis'],
 [3],'정답 ③ – 화살표는 anterior pituitary gland = adenohypophysis. 뇌하수체는 전엽(adenohypophysis)·후엽(neurohypophysis)으로 되어 있고 infundibulum(pituitary stalk)으로 시상하부에 매달림. tuber cinereum은 optic chiasm과 mammillary body 사이(학습지).',['그림 문항'],JK),  # 학습지 677–678쪽
# ── 부신 병변(갈색세포종) 위치 ──
(S,'img2-adrloc',2019,'객40','병변이 있는 해부학적 위치는?(그림)',
 ['liver','kidney','pancreas','gall bladder','adrenal gland'],
 [5],"정답 ⑤ – 보기 중 배운 장기는 부신뿐. 강의록 맨 뒤 pheochromocytoma 사진과 같음: 복부 영상에서 부신의 전형적인 삼각형·'ㅅ' 모양이 안 보이면 부신 질환 의심, 사진에선 신장 앞쪽에 전형적이지 않은 모양의 부신(학습지).",['그림 문항'],JK),  # 학습지 668–669쪽
(S,'img2-adrloc',2015,'객8','다음 사진을 보고 추가적으로 검사해야 하는 장기는?(그림)',
 ['Kidney','Pituitary gland','Parathyroid','Adrenal gland','Thryroid'],
 [4],'정답 ④ – Adrenal medulla tumor인 pheochromocytoma(학습지).',['그림 문항'],JK),  # 학습지 678쪽
(S,'img2-adrloc',2011,'주77','화살표한 병변의 위치는?(그림)',[],[],
 '주관식 – 학습지 정답 Adrenal gland: adrenal medulla tumor인 pheochromocytoma(옛 PPT slide 90)(학습지).',['그림 문항','학습지 사진엔 화살표가 없음(같은 CT에 화살표가 있는 사진은 2015 객8·2012 주53)'],JK),  # 학습지 687쪽
(S,'img2-pheo',2012,'주53','화살표한 병변의 진단명은?(그림)',[],[],
 '주관식 – 학습지 답(해설): Pheochromocytoma(크롬친화세포종/갈색세포종) – 부신수질 크롬친화세포에서 생겨 카테콜아민을 분비. 조영 CT·MRI에서 부신의 크고(대개 4 cm 이상) 불균질한 낭성 종괴, 기능 영상(MIBG)이 더 특이적. FNA 조직검사는 금기(급격한 혈압 상승)(학습지).',['그림 문항','학습지 정답 칸은 비어 있음 – 해설 내용으로 답'],JK),  # 학습지 683–684쪽
# ── 갑상선 결절 초음파(1차 빌드 tnod-usimg에 없는 2012) ──
(S,'img2-usmal',2012,'객36','다음 영상 중 악성일 가능성이 가장 높은 영상은?(그림)',
 ['①번 영상','②번 영상','③번 영상','④번 영상','⑤번 영상'],
 [4],'정답 ④ – irregular margin이 확실한 영상(복원자). 악성 기준: microcalcification, irregular or microlobulated margin, marked hypoechogenicity, taller than wide shape, thick irregular halo, poorly defined margin, capsule invasion, intrinsic hypervascularity(학습지).',['그림 문항','학습지 복원이 불완전 – 선지 사진 다섯 장은 없고, 해설 칸 첫 초음파(④번과 같은 irregular margin 사진으로 실린 것)만 실음. ① 「microcalcification과 약간 비슷한 영상」이라는 복원자 메모만 남음'],JK),  # 학습지 682–683쪽
]
